"""Supplier login. STUB: fill in the real selectors from a portal walkthrough.

Tip: run `playwright codegen <login_url>`, log in by hand, and copy the
generated selectors in here.
"""
from . import config


def login(page) -> None:
    page.goto(config.SUPPLIER_LOGIN_URL)

    # --- Replace these selectors with the real ones from codegen ---
    page.fill("input[name='username']", config.SUPPLIER_USERNAME)
    page.fill("input[name='password']", config.SUPPLIER_PASSWORD)
    page.click("button[type='submit']")
    page.wait_for_load_state("networkidle")

    # MFA note: if the portal asks for a 2FA code here, full automation is not
    # possible without an app password or a human step. Detect and raise early.
    if page.locator("text=verification code").count() > 0:
        raise RuntimeError("MFA required — cannot fully automate this login.")
