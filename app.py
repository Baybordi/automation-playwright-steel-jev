"""Streamlit dashboard to see the automation pipeline, parts and status.

Run:  streamlit run app.py
"""
import json
import os
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "config" / "suppliers.json"
STATE = ROOT / "state.json"
DOWNLOADS = Path(os.environ.get("DOWNLOAD_DIR", ROOT / "downloads"))

st.set_page_config(page_title="Automation Dashboard", page_icon="⚡", layout="wide")

# ---------- helpers ----------
def load_suppliers():
    if CONFIG.exists():
        return json.loads(CONFIG.read_text()).get("suppliers", [])
    return []

def load_state():
    if STATE.exists():
        try:
            return json.loads(STATE.read_text())
        except json.JSONDecodeError:
            return []
    return []

def badge(ok: bool, yes="Ready", no="Not set"):
    return f":green[● {yes}]" if ok else f":red[● {no}]"

# ---------- sidebar ----------
st.sidebar.title("⚡ Automation")
st.sidebar.caption("Playwright · Steel · Jev · local Qwen")
section = st.sidebar.radio(
    "Section",
    ["Overview", "Pipeline", "Suppliers & accounts", "Downloads", "Reconciliation", "Settings"],
)

# ---------- Overview ----------
if section == "Overview":
    st.title("Supplier document automation")
    st.caption("A visual view of the pipeline, its parts and their status.")

    suppliers = load_suppliers()
    seen = load_state()
    dl_count = len(list(DOWNLOADS.glob("*"))) if DOWNLOADS.exists() else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Suppliers configured", len(suppliers))
    c2.metric("Documents downloaded", dl_count)
    c3.metric("Known doc IDs (state)", len(seen))

    st.subheader("Component status")
    env_ok = bool(os.environ.get("SUPPLIER_USERNAME") and os.environ.get("SUPPLIER_PASSWORD"))
    rows = [
        ("Credentials (env)", badge(env_ok), "Loaded from .env — never in code"),
        ("Browser (Playwright)", badge(True), "Drives login + download"),
        ("Steel (optional)", badge(bool(os.environ.get("STEEL_API_KEY")), "Enabled", "Off"), "Cloud browser / anti-bot"),
        ("Jev navigation (optional)", badge(bool(os.environ.get("JEV_API_KEY")), "Enabled", "Off"), "Adaptive navigation"),
        ("Login", ":orange[● Stub]", "Fill in from portal walkthrough"),
        ("Navigate", ":orange[● Stub]", "Fill in from portal walkthrough"),
        ("Download", ":orange[● Stub]", "Idempotency ready; clicks to fill in"),
        ("Extract (local Qwen)", badge(True), "Reads/classifies via Ollama"),
        ("Reconcile", badge(True), "Expected vs downloaded"),
    ]
    st.table({"Part": [r[0] for r in rows],
              "Status": [r[1] for r in rows],
              "Notes": [r[2] for r in rows]})

# ---------- Pipeline ----------
elif section == "Pipeline":
    st.title("The pipeline")
    steps = [
        ("1. Login", "Sign into the supplier portal (credentials from env)"),
        ("2. Navigate", "Go to each account's documents (Playwright; Jev if layout changes)"),
        ("3. Download", "Fetch new documents, skip already-seen (idempotent)"),
        ("4. Extract", "Local Qwen (Ollama) reads & classifies the document"),
        ("5. Reconcile", "Compare expected vs downloaded, flag gaps"),
        ("6. Place", "Upload to the correct customer folder"),
    ]
    cols = st.columns(len(steps))
    for col, (title, desc) in zip(cols, steps):
        with col:
            st.markdown(f"**{title}**")
            st.caption(desc)
    st.divider()
    st.info("Download = code (Playwright). AI is only used for reading/classifying "
            "(Qwen) and optional adaptive navigation (Jev).")

# ---------- Suppliers ----------
elif section == "Suppliers & accounts":
    st.title("Suppliers & accounts")
    suppliers = load_suppliers()
    if not suppliers:
        st.warning("No suppliers configured yet — see config/suppliers.json")
    for s in suppliers:
        with st.expander(f"🏢 {s.get('name', 'Unknown')}", expanded=True):
            st.write("**Document keywords:**", ", ".join(s.get("doc_keywords", [])))
            st.write("**Allowed types:**", ", ".join(s.get("allowed_extensions", [])))
            accts = s.get("accounts", [])
            if accts:
                st.table({"Account": [a.get("account_id") for a in accts],
                          "Customer folder": [a.get("customer_folder") for a in accts]})
            else:
                st.caption("No accounts listed yet.")

# ---------- Downloads ----------
elif section == "Downloads":
    st.title("Downloaded documents")
    if DOWNLOADS.exists():
        files = sorted(DOWNLOADS.glob("*"))
        if files:
            st.table({"File": [f.name for f in files],
                      "Size (KB)": [round(f.stat().st_size / 1024, 1) for f in files]})
        else:
            st.info("No documents downloaded yet.")
    else:
        st.info("No downloads folder yet — it's created on the first run.")
    st.caption(f"Known document IDs in state: {len(load_state())}")

# ---------- Reconciliation ----------
elif section == "Reconciliation":
    st.title("Reconciliation — did we get everything?")
    st.caption("Expected (from the diary/contract) vs what was actually downloaded.")
    st.write("This is what turns *'it downloaded something'* into *'it downloaded everything'*.")
    expected = st.text_area("Expected document IDs (one per line)", "INV-001\nINV-002\nINV-003")
    downloaded = st.text_area("Downloaded document IDs (one per line)", "INV-001\nINV-003")
    if st.button("Reconcile"):
        exp = {x.strip() for x in expected.splitlines() if x.strip()}
        got = {x.strip() for x in downloaded.splitlines() if x.strip()}
        missing = sorted(exp - got)
        c1, c2, c3 = st.columns(3)
        c1.metric("Expected", len(exp))
        c2.metric("Downloaded", len(got))
        c3.metric("Missing", len(missing))
        if missing:
            st.error(f"Missing (need chasing): {', '.join(missing)}")
        else:
            st.success("Complete — nothing missing. ✅")

# ---------- Settings ----------
elif section == "Settings":
    st.title("Settings & environment")
    st.caption("Shows whether each value is set — never the value itself.")
    keys = ["SUPPLIER_USERNAME", "SUPPLIER_PASSWORD", "SUPPLIER_LOGIN_URL",
            "STEEL_API_KEY", "JEV_API_KEY", "OLLAMA_URL", "QWEN_MODEL", "DOWNLOAD_DIR"]
    st.table({"Variable": keys,
              "Set?": ["✅" if os.environ.get(k) else "—" for k in keys]})
    st.info("Fill these in a .env file (copied from .env.example). Never commit .env.")
