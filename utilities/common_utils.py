"""Common utility helpers, including static Excel data reading via Openpyxl."""

from __future__ import annotations

from pathlib import Path
from openpyxl import load_workbook


class CommonUtils:
    """Collection of reusable static utility methods for the test framework."""

    PLACEHOLDER_VALUES = {
        "REPLACE_WITH_USER_ID",
        "REPLACE_WITH_PASSWORD",
        "<USER_ID>",
        "<PASSWORD>",
    }

    @staticmethod
    def read_credentials_from_excel(
        file_path: str | Path,
        sheet_name: str | None = None,
    ) -> tuple[str, str]:
        """Read the single (user_id, password) credential pair from TestData.xlsx.

        Expected row-label layout in Column A / Column B:
            Row 1: User ID  | <user_id>
            Row 2: Password | <password>
        """
        excel_path = Path(file_path)
        if not excel_path.exists():
            raise FileNotFoundError(
                f"Excel test data file not found at '{excel_path}'."
            )

        workbook = load_workbook(filename=excel_path, data_only=True)
        try:
            if sheet_name:
                if sheet_name not in workbook.sheetnames:
                    raise ValueError(
                        f"Worksheet '{sheet_name}' not found in '{excel_path}'."
                    )
                sheet = workbook[sheet_name]
            else:
                sheet = workbook.active

            extracted: dict[str, str] = {}
            for row in sheet.iter_rows(min_col=1, max_col=2, values_only=True):
                raw_label, raw_value = row
                if raw_label is None:
                    continue
                normalized_label = str(raw_label).strip().lower()
                if normalized_label in {"user id", "password"}:
                    extracted[normalized_label] = (
                        "" if raw_value is None else str(raw_value).strip()
                    )
        finally:
            workbook.close()

        user_id = extracted.get("user id", "")
        password = extracted.get("password", "")

        if not user_id or not password:
            raise ValueError(
                f"Missing 'User ID' or 'Password' values in '{excel_path}'. "
                "Ensure Column A has labels 'User ID' and 'Password' with non-empty values in Column B."
            )

        if (
            user_id in CommonUtils.PLACEHOLDER_VALUES
            or password in CommonUtils.PLACEHOLDER_VALUES
        ):
            raise ValueError(
                f"'{excel_path}' still contains placeholder credentials. "
                "Generate credentials on Guru99 Bank and update TestData.xlsx before running login tests."
            )

        return user_id, password
