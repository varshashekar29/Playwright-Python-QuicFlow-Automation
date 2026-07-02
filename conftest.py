# conftest.py
"""
Root conftest.py — shared fixtures for ALL tests in the project.

Fresher explanation:
  A "fixture" is a function that sets up something a test needs.
  Instead of every test creating its own Jira client, API connection, etc.,
  we define it ONCE here and pytest automatically injects it into any test
  that asks for it by name.

  Example: A test that has `def test_foo(source_jira)` automatically
  gets the JiraClient object — no import, no setup code needed in the test.

Fixture scopes:
  session  → created ONCE for the whole test run (expensive objects: API clients)
  function → created fresh for EACH test (when tests must not share state)
"""
from __future__ import annotations

import logging
import os
import pytest
from dotenv import load_dotenv
from api_clients.jira_client import JiraClient
from pages.login_page import LoginPage
from playwright.sync_api import Browser, Page, sync_playwright

# -------------------------------------------------------------------
# Load .env file for local development
# In GitHub Actions CI, env vars come from repository secrets instead
# -------------------------------------------------------------------
load_dotenv()

logger = logging.getLogger(__name__)


def _require_env(var_name: str) -> str:
    """
    Get an environment variable and if there is no variable then error will be displayed
    """
    value = os.getenv(var_name)
    if not value:
        raise EnvironmentError(
            f"\n Required environment variable '{var_name}' is not set!"
        ) 
    return value


# -------------------------------------------------------------------
# Jira Fixtures
# -------------------------------------------------------------------

@pytest.fixture(scope="session")
def source_jira() -> JiraClient:
    """
    API client connected to the SOURCE Jira instance.
    """
    source_url = _require_env("SOURCE_JIRA_URL")
    client = JiraClient(
        base_url=source_url,
        email=_require_env("SOURCE_JIRA_EMAIL"),
        api_token=_require_env("SOURCE_JIRA_API_TOKEN"),
    )
    logger.info("Source Jira client ready: %s", source_url)
    return client


@pytest.fixture(scope="session")
def destination_jira() -> JiraClient:
    """
    API client connected to the DESTINATION Jira instance.

    This is the system where Quicflow syncs TO.
    """
    dest_url = _require_env("DEST_JIRA_URL")
    client = JiraClient(
        base_url=dest_url,
        email=_require_env("DEST_JIRA_EMAIL"),
        api_token=_require_env("DEST_JIRA_API_TOKEN"),
    )
    logger.info("Destination Jira client ready: %s", dest_url)
    return client

@pytest.fixture(scope="session")
def browser():
    """
    Launch a real browser ONCE for the entire test session.
    """
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser: Browser) -> Page:
    """
    Give each test a FRESH browser tab (page).
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="session") 
def logged_in_page(browser):
    """
    Opens Quicflow and logs in ONCE for the whole test session.
    """
    context = browser.new_context()
    page = context.new_page()

    login = LoginPage(page)
    login.open()
    login.login(
        username=_require_env("QUICFLOW_USERNAME"),
        password=_require_env("QUICFLOW_PASSWORD"),
    )
    login.select_org()

    yield page
    context.close()

