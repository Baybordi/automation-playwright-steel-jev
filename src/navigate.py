"""Navigation to the documents page.

Default: plain Playwright steps (reliable for a stable portal).
Optional: a Jev decision model can choose actions when the layout changes.
Keep Playwright as the default; only call Jev where selectors break.
"""
from . import config


def go_to_documents(page, account_id: str) -> None:
    """Navigate to a specific account's documents/invoices page. STUB."""
    # --- Replace with real steps from the portal walkthrough ---
    # e.g. page.click("text=Invoices"); page.select_option(...)
    pass


def jev_decide_next(page, goal: str):
    """Optional: ask Jev what to click next when the page is unfamiliar.

    Only used as a fallback when the hard-coded Playwright steps fail.
    Returns an action for the caller to perform. Stubbed until Jev is wired up.
    """
    if not config.JEV_API_KEY:
        raise RuntimeError("Jev not configured; relying on Playwright steps.")
    # TODO: call Jev with the page state + goal, return the chosen action.
    raise NotImplementedError
