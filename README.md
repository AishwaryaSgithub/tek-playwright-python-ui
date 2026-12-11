SauceDemo Playwright Automation Framework
Overview

This project is a beginner-friendly UI automation framework built using Python, Playwright, and Pytest.

It automates an end-to-end checkout flow on the SauceDemo (Swag Labs) application.

The framework follows the Page Object Model (POM) design pattern to maintain clean, reusable, and maintainable automation code.

Tech Stack
Python
Playwright
Pytest
Pytest HTML Reports
Git and GitHub
Jenkins (CI/CD)
Application Under Test

https://www.saucedemo.com/

Automated Test Scenario

The framework currently automates one end-to-end test scenario:

Launch SauceDemo application.
Login using valid credentials.
Verify successful login and inventory page.
Add Sauce Labs Backpack to the cart.
Navigate to the shopping cart.
Verify the selected product.
Proceed to checkout.
Enter customer information.
Complete the checkout process.
Verify successful order confirmation.
Project Structure
text
saucedemo-playwright-framework/
│
├── config/
│   └── config.py
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── __init__.py
│   └── test_checkout.py
│
├── test_data/
│   └── test_data.py
│
├── reports/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
├── Jenkinsfile
└── README.md

Prerequisites

Install the following before running the framework:

Python 3.11 or newer
Git
VS Code or PyCharm
Setup Instructions
1. Clone the repository
bash
git clone https://github.com/YOUR_USERNAME/saucedemo-playwright-framework.git

cd saucedemo-playwright-framework

2. Create a virtual environment
bash
python -m venv venv

3. Activate the virtual environment

Windows:

bash
venv\Scripts\activate


Mac/Linux:

bash
source venv/bin/activate

4. Install dependencies
bash
pip install -r requirements.txt

5. Install Playwright Chromium browser
bash
playwright install chromium

6. Execute the tests
bash
pytest

7. Execute tests with visible browser

Set headless=False in conftest.py and execute:

bash
pytest -s

Test Reports

After test execution, the HTML report will be generated at:

text
reports/report.html


The framework also generates a JUnit XML report for Jenkins integration.

CI/CD Integration

This project is integrated with Jenkins using a declarative Jenkins pipeline.

The Jenkins pipeline performs the following operations:

Checkout source code from GitHub.
Set up Python virtual environment.
Install project dependencies.
Install Playwright Chromium.
Execute Pytest automation tests.
Archive test reports.

GitHub webhooks can be configured to trigger the Jenkins pipeline automatically whenever new code is pushed to the repository.

SauceDemo Test Credentials

Username:

standard_user

Password:

secret_sauce

These are publicly provided SauceDemo sample credentials.

Framework Design

This framework uses the Page Object Model:

Pages: Store locators and page-specific actions.
Tests: Store test scenarios and validations.
Config: Stores application configuration.
Test Data: Stores reusable test information.
Conftest: Manages browser setup and teardown.
Future Enhancements
Cross-browser testing.
Parallel test execution.
Allure reporting.
Logging.
Screenshot capture on test failures.
Docker integration.
Enhanced Jenkins CI/CD pipeline.