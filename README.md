# OpenCart Admin — Selenium Python Hybrid Framework

**App Under Test:** [https://demo.opencart.com/admin](https://demo.opencart.com/admin)
**Credentials:** Username: `demo` | Password: `demo`
**Test Focus:** Sales → Orders → View / Change Status / Add Notes

---

## Folder Structure

```
OpenCartAdminFramework/
│
├── PageObjects/              ← Page Object Model layer (one class per page)
│   ├── __init__.py
│   ├── LoginPage.py          ← Admin login page
│   ├── OrdersPage.py         ← Sales > Orders list, filter, search
│   └── OrderDetailPage.py    ← Individual order: status change, history, notes
│
├── testcases/                ← All test suites (pytest test files)
│   ├── __init__.py
│   ├── test_login.py         ← 10 login tests (positive + negative + parametrized)
│   ├── test_orders_list.py   ← 13 orders list tests (filter, DDT, exceptions)
│   └── test_order_detail.py  ← 16 order detail tests (status, notes, IFrame, E2E)
│
├── utilities/                ← Reusable framework layer
│   ├── __init__.py
│   ├── base_page.py          ← ALL Selenium helpers (locators, waits, dropdowns...)
│   ├── driver_factory.py     ← WebDriver factory (Chrome / Firefox / Edge)
│   ├── config_reader.py      ← Reads configurations/config.yaml
│   ├── excel_reader.py       ← Reads .xlsx test data files
│   └── logger.py             ← Rotating file + console logger
│
├── TestData/                 ← Excel test data files
│   ├── generate_test_data.py ← Run once to create .xlsx files
│   └── orders_test_data.xlsx ← 3 sheets: FilterTests, StatusChanges, LoginTests
│
├── configurations/           ← YAML config file
│   └── config.yaml           ← URL, credentials, browser, timeouts
│
├── Logs/                     ← Auto-created log files (rotating)
├── Screenshots/              ← Auto-saved screenshots (on failure + manual)
├── Reports/                  ← HTML + Allure test reports
│
├── conftest.py               ← Fixtures, hooks, CLI options, markers
├── pytest.ini                ← pytest settings, markers, log config
├── requirements.txt          ← All Python dependencies
└── Run.bat                   ← Windows one-click runner
```

---

## Step-by-Step Setup

### Step 1 — Prerequisites

| Requirement | Version | Check with |
|---|---|---|
| Python | 3.9+ | `python --version` |
| Google Chrome | Latest | Open Chrome → Settings → About |
| Git | Any | `git --version` |

---

### Step 2 — Clone the Project

```bash
git clone <your-repo-url>
cd OpenCartAdminFramework
```

---

### Step 3 — Create Virtual Environment

```bash
# Create
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — Mac/Linux
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

---

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `selenium` — core browser automation
- `pytest` — test runner
- `pytest-html` — HTML test reports
- `pytest-xdist` — parallel test execution
- `allure-pytest` — Allure reporting
- `openpyxl` — read Excel test data
- `PyYAML` — read config.yaml
- `webdriver-manager` — auto-downloads ChromeDriver/GeckoDriver

> **No manual ChromeDriver download needed.** `webdriver-manager` handles it automatically.

---

### Step 5 — Generate Excel Test Data

```bash
python TestData/generate_test_data.py
```

Creates `TestData/orders_test_data.xlsx` with 3 sheets:
- `FilterTests` — Order IDs to filter by
- `StatusChanges` — Status + comment combinations
- `LoginTests` — Login credential scenarios

---

### Step 6 — Verify Configuration

Open `configurations/config.yaml` and confirm:

```yaml
base_url: "https://demo.opencart.com/admin"
admin_username: "demo"
admin_password: "demo"
browser: "chrome"
headless: false
```

---

## Running Tests

### Option A — Run.bat (Windows, easiest)

```
Double-click Run.bat
```

Or from CMD with a specific suite:

```bat
Run.bat              ← All tests
Run.bat smoke        ← Smoke tests only
Run.bat orders       ← Orders tests only
Run.bat login        ← Login tests only
Run.bat allure       ← Full suite + Allure report
Run.bat parallel     ← 4 parallel workers
Run.bat headless     ← All tests, no browser window
```

---

### Option B — pytest commands (cross-platform)

```bash
# Run all tests
pytest

# Run by marker
pytest -m smoke
pytest -m "orders and not ddt"
pytest -m e2e
pytest -m negative

# Run specific file
pytest testcases/test_order_detail.py -v
pytest testcases/test_orders_list.py::TestOrdersFilter -v

# Run single test by name
pytest -k "test_change_status_to_processing"

# Change browser at runtime
pytest --browser=firefox
pytest --browser=edge
pytest --browser=chrome --headless=true

# Parallel execution (4 workers)
pytest -n 4

# Stop on first failure
pytest -x

# Re-run only last failed
pytest --lf

# Full verbose + live logs
pytest -v -s --log-cli-level=DEBUG
```

---

### Option C — Allure Report

```bash
# Run tests and generate results
pytest --alluredir=Reports/allure-results

# Generate HTML report
allure generate Reports/allure-results --clean -o Reports/allure-report

# Open in browser
allure open Reports/allure-report
```

> Install Allure CLI: https://docs.qameta.io/allure/#_installing_a_commandline

---

## Test Coverage

| Suite | File | Tests | Markers |
|---|---|---|---|
| Login | test_login.py | 10 | smoke, login, negative |
| Orders List | test_orders_list.py | 13 | smoke, orders, ddt, negative |
| Order Detail | test_order_detail.py | 16 | smoke, order_detail, status_change, e2e, iframe, ddt |
| **Total** | | **~39** | |

---

## Framework Features Demonstrated

| Feature | Where |
|---|---|
| **Page Object Model** | `PageObjects/` — one class per page, locators as constants |
| **Hybrid** (POM + DDT + Keyword) | POM pages + Excel data + BasePage keyword methods |
| **All 8 Locator Strategies** | `utilities/base_page.py` — ID, Name, XPath, CSS, Class, Tag, LinkText, Partial |
| **Implicit Waits** | `driver_factory.py` → `driver.implicitly_wait(10)` |
| **Explicit Waits** | `base_page.py` — `WebDriverWait` + `EC` conditions |
| **Dropdown (Select)** | `base_page.py` — by text, value, index; used in `OrderDetailPage` |
| **IFrame switching** | `base_page.py` + `test_order_detail.py::TestOrderDetailIFrame` |
| **Screenshots** | Auto on failure (conftest hook) + manual in tests + element-level |
| **Custom Assertions** | `base_page.py` — assert methods that auto-screenshot on fail |
| **Exception Handling** | `StaleElement`, `Timeout`, `NoSuchElement`, `ElementClickIntercepted` |
| **Action Chains** | `base_page.py` — hover, double-click, right-click, drag-and-drop |
| **JavaScript Executor** | `base_page.py` — js_click, js_scroll_to, js_set_value |
| **Alert handling** | `base_page.py` — accept_alert, dismiss_alert |
| **Data-Driven (Excel)** | `excel_reader.py` + `orders_test_data.xlsx` (3 sheets) |
| **Parametrize** | `@pytest.mark.parametrize` in login + order status tests |
| **Allure reporting** | `allure-pytest` — screenshots attached to report |
| **HTML reporting** | `pytest-html` with failure screenshots embedded |
| **Parallel execution** | `pytest-xdist` `-n 4` |
| **Multi-browser** | Chrome / Firefox / Edge via `webdriver-manager` |
| **Logging** | Per-module rotating file + console via `logger.py` |
| **Config management** | `config.yaml` → singleton `ConfigReader` |
| **Fixtures** | `conftest.py` — driver, logged_in, orders_page, order_detail |

---

## Key Interview Topics This Project Covers

### 1. Why Hybrid Framework?
Pure POM gives maintainability. Adding Data-Driven (Excel) gives coverage without duplication. Keyword-Driven helpers in `BasePage` give reusability across pages. Hybrid = best of all three.

### 2. Implicit vs Explicit Waits
- **Implicit** → set once globally in `DriverFactory`, applies to all `find_element` calls
- **Explicit** → `WebDriverWait` + `EC` for specific conditions (clickable, visible, text present)
- **Never mix both** — can cause unpredictable timeouts

### 3. How Page Object Model works here
Each page has a `Locators` class (constants) and a `Page` class (methods). Tests only call page methods — never interact with Selenium directly. When a locator changes, you update one line.

### 4. How Data-Driven Testing works
`ExcelReader` reads rows from `.xlsx` sheets. Tests loop over rows or use `@pytest.mark.parametrize` with the data. New scenarios = add a row in Excel, no code change.

### 5. How screenshots work
Two levels:
- `conftest.py` hook (`pytest_runtest_makereport`) → auto-captures on **any** test failure
- `BasePage.take_screenshot()` → manual capture at specific points + attached to Allure

---

## Debugging

```bash
# See full error tracebacks
pytest --tb=long

# Print all stdout (print statements visible)
pytest -s

# Run one specific test verbosely
pytest testcases/test_order_detail.py::TestOrderStatusChange::test_change_status_to_processing -v -s

# Check which tests would run (dry run)
pytest --collect-only

# Run only tests with a keyword in their name
pytest -k "status"
```
