
import pytest
from selenium import webdriver
from pathlib import Path
import re

from utils.screenshot import capture_screenshot


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser selection: chrome, firefox, edge"
    )


@pytest.fixture
def driver(request):

    browser = request.config.getoption("--browser").lower()

    # Browser setup
    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "firefox":
        driver = webdriver.Firefox()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()

    # Test execution
    yield driver

    # Browser teardown
    driver.quit()

# Pytest hook: Capture screenshot on test failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only when test execution fails
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver is not None:

            # Create screenshots folder in project root
            screenshot_dir = Path(item.config.rootpath) / "screenshots"

            # Get test name
            test_name = re.sub(r'[^A-Za-z0-9_-]', '_', item.nodeid)

            # Capture screenshot
            capture_screenshot(
                driver,
                test_name,
                str(screenshot_dir)
            )
