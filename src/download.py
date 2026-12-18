"""Download documents, skipping ones already fetched (idempotent)."""
import json
from pathlib import Path

from . import config

STATE_FILE = config.ROOT / "state.json"


def _load_state() -> set:
    if STATE_FILE.exists():
        return set(json.loads(STATE_FILE.read_text()))
    return set()


def _save_state(seen: set) -> None:
    STATE_FILE.write_text(json.dumps(sorted(seen)))


def download_new(page, account_id: str) -> list[Path]:
    """Download documents for an account that we haven't seen before.

    Returns the list of newly saved file paths. STUB for the actual clicks.
    """
    seen = _load_state()
    config.DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
    new_files: list[Path] = []

    # --- Replace with real download loop from the walkthrough ---
    # for row in page.locator("table.invoices tr").all():
    #     doc_id = row.get_attribute("data-id")
    #     if doc_id in seen:
    #         continue
    #     with page.expect_download() as dl:
    #         row.locator("a.download").click()
    #     path = config.DOWNLOAD_DIR / f"{account_id}_{doc_id}.pdf"
    #     dl.value.save_as(path)
    #     seen.add(doc_id)
    #     new_files.append(path)

    _save_state(seen)
    return new_files
