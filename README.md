# 🧪 saucedemo-tests

[![tests](https://github.com/demid-skachkov/saucedemo-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/demid-skachkov/saucedemo-tests/actions/workflows/tests.yml)
[![Allure report](https://img.shields.io/badge/Allure-live%20report-8b7cf6)](https://demid-skachkov.github.io/saucedemo-tests/)

UI autotests and manual QA examples for [Swag Labs](https://www.saucedemo.com), a public demo shop made for test practice.

**Stack:** Python, pytest, Playwright, Page Object, Allure, GitHub Actions

📈 **[Open the latest Allure report](https://demid-skachkov.github.io/saucedemo-tests/)**, it is published after every push.

## 🔎 What is covered

| Area | Checks |
|---|---|
| 🔐 Login | valid user, wrong password, locked user, empty fields, closed pages, logout |
| 🗂️ Catalog | sorting in four directions, product cards, product page |
| 🛒 Cart | adding, removing, page reload |
| 💳 Checkout | full purchase, order total, required fields |
| 🐞 Known bugs | three reported bugs, expected to fail until fixed |

## 📋 Manual part

- [Smoke checklist](docs/checklist.md)
- [Test cases](docs/test-cases.md)
- [Bug reports](docs/bug-reports.md)

## 🚀 Run it

~~~bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                         # everything
pytest -m smoke                # short run
pytest --headed --slowmo 500   # watch the browser
~~~

## 🧱 Structure

~~~text
pages/   Page Objects: locators and actions
tests/   tests and fixtures
docs/    checklist, test cases, bug reports
~~~

🌱 This is my learning project, I extend it as I learn.
