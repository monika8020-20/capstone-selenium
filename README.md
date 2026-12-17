# Guru99 Bank V4 — Pytest + Selenium POM Automation Framework

**Skill Up – SDET Track (Bronze Badge) Capstone Project**

An automated UI test framework built with **Python**, **Pytest**, and **Selenium WebDriver** using the **Page Object Model (POM)** design pattern. All environment values (URL, browser choice, expected page titles, wait timeouts, and Excel file path) are stored in `.env`, and the single login credential pair is read from `test_data/TestData.xlsx` via a static utility method using `openpyxl`.

---

## 1. Project Structure

```text
e:\selenium\
├── .env                        # Environment variables (URL, BROWSER, titles, paths)
├── .env.example                # Template environment configuration
├── .gitignore                  # Git ignore rules
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation and run guide
├── config/
│   ├── __init__.py
│   └── config_reader.py        # Loads .env using python-dotenv (no hardcoded values)
├── pages/
│   ├── __init__.py
│   ├── base_page.py            # Common Selenium wait, click, input, and navigation helpers
│   ├── login_page.py           # Login Page Object (UserID, Password, LOGIN, RESET)
│   └── home_page.py            # Manager Home Page Object (Manager, New Customer links)
├── utilities/
│   ├── __init__.py
│   ├── common_utils.py         # Contains @staticmethod read_credentials_from_excel()
│   └── driver_factory.py       # Creates Chrome or Edge WebDriver instances
├── test_data/
│   ├── TestData.xlsx           # External Excel file storing single User ID & Password
│   └── create_test_data.py     # Helper script to generate/update TestData.xlsx
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Pytest fixtures, CLI options (--browser, --headless), failure screenshots
│   └── test_guru99_bank.py     # Automated test cases TC-1 through TC-5
└── reports/                    # Generated HTML reports and failure screenshots
```

---

## 2. Automated Test Cases Covered

| Test ID | Function Name | Verification Summary |
|---|---|---|
| **TC-1** | `test_tc01_validate_login_page_title` | Navigates to `BASE_URL` and asserts title equals `LOGIN_PAGE_TITLE` (`Guru99 Bank Home Page`). |
| **TC-2** | `test_tc02_validate_login_page_ui_elements` | Validates presence of `UserID` & `Password` fields/labels and `LOGIN` & `RESET` buttons. |
| **TC-3** | `test_tc03_validate_successful_login` | Reads single credential from `TestData.xlsx` via `CommonUtils.read_credentials_from_excel()`, populates credentials (verifying field values), clicks `LOGIN`, and validates screen traversal to the Home Screen. |
| **TC-4** | `test_tc04_validate_home_page_title` | Logs in per TC-3 and asserts title equals `HOME_PAGE_TITLE` (`Guru99 Bank Manager HomePage`). |
| **TC-5** | `test_tc05_validate_home_page_ui_elements` | Logs in per TC-3 and validates presence of `Manager` and `New Customer` hyperlinks. |

---

## 3. Prerequisites

1. **Python 3.10+** installed and on your `PATH`.
2. **Google Chrome** and/or **Microsoft Edge** installed on your machine.
3. **Internet connectivity** to access `https://demo.guru99.com/V4/` (Selenium 4's built-in Selenium Manager also downloads matching browser drivers automatically on first run if not already cached).

---

## 4. Step-by-Step Setup

### Step 1: Open PowerShell in the Project Directory
```powershell
cd e:\selenium
```

### Step 2: Create and Activate a Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> If PowerShell blocks script execution, run this once for your user account and then re-run `.\.venv\Scripts\Activate.ps1`:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### Step 3: Install Required Dependencies
```powershell
pip install -r requirements.txt
```

Installed packages:
- `selenium` — Browser automation & Selenium Manager
- `pytest` — Test runner & fixture engine
- `openpyxl` — Excel `.xlsx` reader/writer
- `python-dotenv` — `.env` file loader
- `pytest-html` — Self-contained HTML test reports

### Step 4: Generate Guru99 Credentials & Update `TestData.xlsx`
> **Important:** Guru99 Demo Bank temporary credentials expire every ~20 days. You must generate valid credentials manually before running `TC-3`, `TC-4`, and `TC-5`.

1. Open `https://demo.guru99.com/V4/` in a browser.
2. Scroll down to **"Steps To Generate Access"** and click the **"here"** hyperlink.
3. Enter your email address and click **Submit**.
4. Note the generated **User ID** (e.g., `mngr123456`) and **Password**.
5. Populate `test_data\TestData.xlsx` using either option below:

   **Option A — Using the helper script (recommended):**
   ```powershell
   python test_data\create_test_data.py --uid YOUR_USER_ID --password YOUR_PASSWORD
   ```

   **Option B — Manually in Microsoft Excel:**
   Open `test_data\TestData.xlsx` and ensure the active worksheet has:
   | Column A | Column B |
   |---|---|
   | `User ID` | `YOUR_USER_ID` |
   | `Password` | `YOUR_PASSWORD` |

### Step 5: Verify or Edit `.env` Configuration
Ensure `.env` exists in `e:\selenium\.env` (copy from `.env.example` if needed):

```dotenv
BASE_URL=https://demo.guru99.com/V4/
BROWSER=chrome
LOGIN_PAGE_TITLE=Guru99 Bank Home Page
HOME_PAGE_TITLE=Guru99 Bank Manager HomePage
TEST_DATA_PATH=test_data/TestData.xlsx
EXPLICIT_WAIT=15
HEADLESS=false
```

- To switch the default browser via `.env`, set `BROWSER=chrome` or `BROWSER=edge`.
- To run without visible browser windows, set `HEADLESS=true`.

---

## 5. How to Run the Tests

Make sure your virtual environment is activated (`(.venv)` prompt prefix) and you are in `e:\selenium`.

### Run the Full Test Suite (Uses `.env` Browser Setting)
```powershell
pytest -v
```

### Run on Google Chrome
```powershell
pytest -v --browser=chrome
```

### Run on Microsoft Edge
```powershell
pytest -v --browser=edge
```

### Run in Headless Mode (Override `.env` from CLI)
```powershell
pytest -v --browser=chrome --headless=true
pytest -v --browser=edge --headless=true
```

### Run Individual Test Cases
```powershell
# TC-1: Login page title
pytest -v -k "tc01"

# TC-2: Login page UI elements
pytest -v -k "tc02"

# TC-3: Successful login with TestData.xlsx
pytest -v -k "tc03"

# TC-4: Home page title after login
pytest -v -k "tc04"

# TC-5: Home page hyperlinks (Manager, New Customer)
pytest -v -k "tc05"
```

### Generate an HTML Test Execution Report
```powershell
pytest -v --html=reports/report.html --self-contained-html
```
After execution, open `e:\selenium\reports\report.html` in any browser to view the detailed test report.

---

## 6. Failure Artifacts & Troubleshooting

- **Failure Screenshots:** Automatically saved to `reports/screenshots/<test_name>_<timestamp>.png` whenever a test fails.
- **`ValueError: 'test_data\TestData.xlsx' still contains placeholder credentials`:**
  Run `python test_data\create_test_data.py --uid <USER_ID> --password <PASSWORD>` with valid Guru99 Bank credentials.
- **Browser alert `"User or Password is not valid"` during TC-3/4/5:**
  Your Guru99 Demo Bank credentials have expired or contain a typo. Generate fresh credentials on `https://demo.guru99.com/V4/` and update `test_data\TestData.xlsx`.
- **Edge or Chrome fails to launch:**
  Ensure Chrome or Edge is installed and up to date, and that you have internet access on the first run so Selenium Manager can resolve the matching driver.
