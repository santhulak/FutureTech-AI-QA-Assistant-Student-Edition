from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from .review import approved_cases

HEADERS = ["Test Case ID", "Title", "Source Page", "Preconditions", "Test Data",
           "Steps", "Expected Result", "Test Type", "Priority", "Review Status"]

def export_approved_cases(cases: list[dict], output_path: str) -> str:
    selected = approved_cases(cases)
    wb = Workbook()
    ws = wb.active
    ws.title = "Approved Test Cases"
    ws.append(HEADERS)
    for case in selected:
        ws.append([
            case.get("test_case_id", ""),
            case.get("title", ""),
            case.get("source_page", ""),
            "\n".join(case.get("preconditions", [])),
            str(case.get("test_data", {})),
            "\n".join(case.get("steps", [])),
            case.get("expected_result", ""),
            ", ".join(case.get("test_type", [])),
            case.get("priority", ""),
            case.get("review_status", "")
        ])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(wrap_text=True)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    widths = [16, 42, 38, 32, 24, 55, 55, 22, 14, 18]
    for idx, width in enumerate(widths, 1):
        ws.column_dimensions[chr(64 + idx)].width = width
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return str(path)
