# Playwright + Python – UI tests for Swag Labs

![Playwright tests](https://github.com/Barboara/playwright-python-saucedemo/actions/workflows/tests.yml/badge.svg)

Automated end-to-end UI tests for the public demo shop [Swag Labs](https://www.saucedemo.com/),
written in **Python** with **Playwright** and **pytest**, using the **Page Object Model**.

> Practice project on a public demo application – it contains no data or code from any employer or client.

## What is tested

| Area | Tests |
|---|---|
| Login | valid login, locked user, validation of empty username / password and wrong password, logout |
| Products | 6 products displayed, sorting Z–A, price low–high, price high–low |
| Cart | add product, add two products, remove product, cart content |
| Checkout | required field validation, complete order end-to-end incl. item total, tax and total |

**16 tests in total.** Manual test cases for the same application: [manual-testing-portfolio](https://github.com/Barboara/manual-testing-portfolio).

## Project structure

```
pages/              Page Objects (LoginPage, InventoryPage, CartPage, CheckoutPage)
tests/              Test files (pytest)
conftest.py         Shared fixtures (login page, logged-in user)
.github/workflows/  GitHub Actions – runs the tests on every push
```

## How to run locally

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
playwright install chromium
pytest                          # headless
pytest --headed                 # watch the browser
```

An HTML report is created in `report/report.html`.

## CI

Tests run automatically in **GitHub Actions** on every push to `main`. The HTML report is available as a build artifact.

## Tech stack

Python 3.12 · Playwright · pytest · pytest-html · GitHub Actions

## Author

**Barbora Škuntová** – QA Tester / Test Analyst, ISTQB® Certified Tester Foundation Level
[LinkedIn](https://www.linkedin.com/in/barbora-skuntova)
