"""Helper script to create or update test_data/TestData.xlsx."""

from __future__ import annotations

import argparse
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font


DEFAULT_OUTPUT_PATH = Path(__file__).resolve().parent / "TestData.xlsx"


def create_test_data_excel(
    user_id: str,
    password: str,
    output_path: Path = DEFAULT_OUTPUT_PATH,
) -> Path:
    """Create TestData.xlsx with row labels 'User ID' and 'Password'."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Credentials"

    rows = [
        ("User ID", user_id),
        ("Password", password),
    ]
    for row_idx, (label, value) in enumerate(rows, start=1):
        label_cell = sheet.cell(row=row_idx, column=1, value=label)
        label_cell.font = Font(bold=True)
        sheet.cell(row=row_idx, column=2, value=value)

    sheet.column_dimensions["A"].width = 16
    sheet.column_dimensions["B"].width = 28

    workbook.save(output_path)
    workbook.close()
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create or update TestData.xlsx with Guru99 Bank login credentials."
    )
    parser.add_argument(
        "--uid",
        default="REPLACE_WITH_USER_ID",
        help="Guru99 Bank User ID (e.g., mngr123456).",
    )
    parser.add_argument(
        "--password",
        default="REPLACE_WITH_PASSWORD",
        help="Guru99 Bank Password.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output Excel path (defaults to test_data/TestData.xlsx).",
    )
    args = parser.parse_args()
    created_path = create_test_data_excel(args.uid, args.password, args.output)
    print(f"Created Excel test data file at: {created_path}")


if __name__ == "__main__":
    main()
