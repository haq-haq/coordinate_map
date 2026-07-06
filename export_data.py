"""从 Excel 导出案件数据为 JSON，供地图页面使用。"""
import json
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
EXCEL = ROOT / "案件数据整理表_含经纬度(1).xlsx"
OUTPUT = ROOT / "data" / "cases.json"


def export_cases() -> int:
    wb = load_workbook(EXCEL, read_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(values_only=True))
    headers = [str(h) for h in rows[0]]
    cases = []

    for row in rows[1:]:
        record = {headers[i]: row[i] for i in range(len(headers))}
        lng, lat = record.get("经度"), record.get("纬度")
        if lng in (None, "") or lat in (None, ""):
            continue
        try:
            float(lng)
            float(lat)
        except (TypeError, ValueError):
            continue
        cases.append(record)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as f:
        json.dump({"headers": headers, "cases": cases}, f, ensure_ascii=False, indent=2)

    return len(cases)


if __name__ == "__main__":
    count = export_cases()
    print(f"已导出 {count} 条有效记录到 {OUTPUT}")
