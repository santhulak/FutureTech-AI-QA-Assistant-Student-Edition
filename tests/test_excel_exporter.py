from openpyxl import load_workbook
from app.ai_engine.excel_exporter import export_approved_cases

def test_export_contains_approved_cases_only(tmp_path):
    cases = [
        {"test_case_id":"TC-001","title":"Approved","review_status":"Approved","steps":["Open page"]},
        {"test_case_id":"TC-002","title":"Pending","review_status":"Pending","steps":["Open page"]},
    ]
    path = tmp_path / "approved.xlsx"
    export_approved_cases(cases, str(path))
    wb = load_workbook(path)
    ws = wb["Approved Test Cases"]
    rows = list(ws.values)
    assert len(rows) == 2
    assert rows[1][0] == "TC-001"
