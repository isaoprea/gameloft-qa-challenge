# 🎮 Ludigames QA Automation Suite

Automated test suite for [play.ludigames.com](https://play.ludigames.com) — built as part of the Gameloft QA Automation & AI Internship challenge.

---

## 🛠️ Tech Stack

- **Python 3.11+**
- **Playwright** — UI/browser automation
- **pytest** — test runner
- **requests** — API/HTTP tests
- **pytest-html** — HTML test reports

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/isaoprea/gameloft-qa-challenge.git

cd gameloft-qa-challenge


# 2. Create and activate virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install playwright pytest pytest-playwright requests pytest-html

# 4. Install Playwright browsers
playwright install chromium
```

---

##  Running the Tests

```bash
# Run all tests
pytest test_ludigames.py -v

# Run with HTML report
pytest test_ludigames.py -v --html=report.html --self-contained-html

# Run only API tests
pytest test_ludigames.py -v -k "api"

# Run only UI tests
pytest test_ludigames.py -v -k "ui"
```

---

## 🧪 Test Scenarios

| # | Test Name | Type | Why I chose it |
|---|-----------|------|----------------|
| 1 | `test_api_homepage_200_and_fast` | API | The homepage is the entry point of the entire platform. If it's down or slow, no user can reach anything. This is the most critical check. |
| 2 | `test_api_categories_respond_200` | API | Category pages are the main navigation paths. A broken category URL means users can't browse games — a silent but serious failure. |
| 3 | `test_api_production_headers` | API | Verifying that the server sends correct HTTP headers ensures the response is well-formed and the CDN/server is configured properly. |
| 4 | `test_ui_search_e2e` | UI | Search is the fastest way users find specific games. If results don't appear, the feature is completely broken from a user perspective. |
| 5 | `test_ui_category_navigation` | UI | Clicking a category must actually change the page. This confirms the navigation links are functional, not just visually present. |
| 6 | `test_ui_play_button_visible` | UI | A game page that loads incorrectly is the most embarrassing failure — it's the core purpose of the site. |
| 7 | `test_ui_mobile_viewport` | UI | A large share of users play on mobile. Verifying that navigation elements are visible on an iPhone 12 viewport catches responsive design regressions. |

---

## Test Results
![Test Results](results.png)