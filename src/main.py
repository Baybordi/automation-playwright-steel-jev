"""Orchestrate the pipeline: login -> navigate -> download -> reconcile.

Run:  python -m src.main
"""
from . import config, download, login, navigate, reconcile
from .browser import get_browser


def run() -> None:
    suppliers = config.load_suppliers()["suppliers"]

    with get_browser(headless=True) as browser:
        page = browser.new_page()

        for supplier in suppliers:
            print(f"== {supplier['name']} ==")
            login.login(page)

            all_downloaded: list[str] = []
            for account in supplier["accounts"]:
                acc_id = account["account_id"]
                navigate.go_to_documents(page, acc_id)
                files = download.download_new(page, acc_id)
                all_downloaded += [f.name for f in files]
                print(f"  {acc_id}: {len(files)} new document(s)")

            # Reconcile against what we expected (fill in expected list per supplier).
            expected: list[str] = []  # TODO: build from the diary / contract
            report = reconcile.reconcile(expected, all_downloaded)
            print(f"  reconcile: {report}")


if __name__ == "__main__":
    run()
