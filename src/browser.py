"""Browser setup. Default = local Playwright. Optional = Steel cloud browser."""
from contextlib import contextmanager

from playwright.sync_api import sync_playwright

from . import config


@contextmanager
def get_browser(headless: bool = True):
    """Yield a Playwright browser.

    If STEEL_API_KEY is set, connect to a Steel cloud browser over CDP
    (better sessions / anti-bot). Otherwise launch a local Chromium.
    """
    with sync_playwright() as p:
        if config.STEEL_API_KEY:
            # Steel exposes a CDP endpoint you connect Playwright to.
            cdp_url = f"wss://connect.steel.dev?apiKey={config.STEEL_API_KEY}"
            browser = p.chromium.connect_over_cdp(cdp_url)
        else:
            browser = p.chromium.launch(headless=headless)
        try:
            yield browser
        finally:
            browser.close()
