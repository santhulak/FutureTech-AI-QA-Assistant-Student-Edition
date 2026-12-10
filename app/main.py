import json
import streamlit as st
from app.config import GEMINI_API_KEY, GEMINI_MODEL, INSPECTION_DIR, SCREENSHOT_DIR, EXPORT_DIR, MAX_DISCOVERED_PAGES, PAGE_TIMEOUT_MS
from app.crawler.page_inspector import inspect_page
from app.crawler.url_discovery import discover_same_domain_urls
from app.ai_engine.generator import generate_local_demo_cases, generate_gemini_cases
from app.ai_engine.review import set_review_status, approved_cases
from app.ai_engine.excel_exporter import export_approved_cases

st.set_page_config(page_title="FutureTech AI QA Assistant — Student Edition", page_icon="🧪", layout="wide")
st.title("FutureTech AI QA Assistant")
st.caption("GitHub Student Edition | Educational starter project")

st.warning("Use only websites you own or are authorised to test. Do not bypass login, MFA, CAPTCHA, or access controls. Treat generated cases as drafts.")

if "inspection" not in st.session_state:
    st.session_state.inspection = None
if "cases" not in st.session_state:
    st.session_state.cases = []

tab1, tab2, tab3, tab4 = st.tabs(["Inspect Website", "Generate Test Cases", "Review Cases", "Export"])

with tab1:
    st.subheader("Website inspection")
    url = st.text_input("Authorised website URL", placeholder="https://example.com")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Inspect this page", type="primary"):
            if not url.strip():
                st.error("Enter a URL first.")
            else:
                with st.spinner("Inspecting page..."):
                    try:
                        st.session_state.inspection = inspect_page(
                            url, str(INSPECTION_DIR), str(SCREENSHOT_DIR), PAGE_TIMEOUT_MS
                        )
                        if st.session_state.inspection.get("success"):
                            st.success("Inspection completed.")
                        else:
                            st.error(st.session_state.inspection.get("error", "Inspection failed."))
                    except Exception as exc:
                        st.error(str(exc))
    with col2:
        if st.button("Discover same-domain pages"):
            if not url.strip():
                st.error("Enter a URL first.")
            else:
                try:
                    pages = discover_same_domain_urls(url, MAX_DISCOVERED_PAGES, PAGE_TIMEOUT_MS)
                    st.session_state.discovered_pages = pages
                    st.success(f"Discovered {len(pages)} page(s).")
                except Exception as exc:
                    st.error(str(exc))
    if getattr(st.session_state, "discovered_pages", None):
        st.write("Discovered pages")
        st.write(st.session_state.discovered_pages)
    if st.session_state.inspection:
        st.json(st.session_state.inspection)

with tab2:
    st.subheader("Generate draft manual test cases")
    if not st.session_state.inspection:
        st.info("Inspect a page first.")
    else:
        mode = st.radio("Generation mode", ["Local demo (no API key)", "Gemini (optional)"])
        if st.button("Generate draft cases", type="primary"):
            try:
                if mode.startswith("Gemini"):
                    st.session_state.cases = generate_gemini_cases(
                        st.session_state.inspection, GEMINI_API_KEY, GEMINI_MODEL
                    )
                else:
                    st.session_state.cases = generate_local_demo_cases(st.session_state.inspection)
                st.success(f"Generated {len(st.session_state.cases)} draft case(s). Review them before use.")
            except Exception as exc:
                st.error(f"Generation failed: {exc}")
    if st.session_state.cases:
        st.dataframe(st.session_state.cases, use_container_width=True)

with tab3:
    st.subheader("Human review")
    if not st.session_state.cases:
        st.info("Generate cases first.")
    else:
        for idx, case in enumerate(st.session_state.cases):
            with st.expander(f"{case.get('test_case_id')} — {case.get('title')}"):
                case["title"] = st.text_input("Title", case.get("title", ""), key=f"title_{idx}")
                case["expected_result"] = st.text_area("Expected result", case.get("expected_result", ""), key=f"expected_{idx}")
                steps = st.text_area("Steps (one per line)", "\n".join(case.get("steps", [])), key=f"steps_{idx}")
                case["steps"] = [line.strip() for line in steps.splitlines() if line.strip()]
                status = st.selectbox("Review status", ["Pending", "Needs Review", "Approved", "Rejected"],
                                      index=["Pending", "Needs Review", "Approved", "Rejected"].index(case.get("review_status", "Pending")),
                                      key=f"status_{idx}")
                st.session_state.cases[idx] = set_review_status(case, status)
        st.write(f"Total: {len(st.session_state.cases)} | Approved: {len(approved_cases(st.session_state.cases))}")

with tab4:
    st.subheader("Approved-only Excel export")
    if not st.session_state.cases:
        st.info("Generate and review cases first.")
    else:
        approved = approved_cases(st.session_state.cases)
        st.write(f"{len(approved)} approved case(s) will be included.")
        if st.button("Create approved Excel workbook"):
            output = EXPORT_DIR / "approved_test_cases.xlsx"
            path = export_approved_cases(st.session_state.cases, str(output))
            with open(path, "rb") as f:
                st.download_button("Download Excel workbook", f, file_name="approved_test_cases.xlsx",
                                   mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
