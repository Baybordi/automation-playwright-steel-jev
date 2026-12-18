"""Reconciliation: compare what we EXPECTED vs what we DOWNLOADED, flag gaps.

This is what turns 'it downloaded something' into 'it downloaded everything'.
"""


def reconcile(expected: list[str], downloaded: list[str]) -> dict:
    """Return which expected items are missing and which extras appeared."""
    expected_set, downloaded_set = set(expected), set(downloaded)
    missing = sorted(expected_set - downloaded_set)
    extra = sorted(downloaded_set - expected_set)
    return {
        "expected": len(expected_set),
        "downloaded": len(downloaded_set),
        "missing": missing,      # -> needs chasing / supplier download
        "extra": extra,
        "complete": not missing,
    }
