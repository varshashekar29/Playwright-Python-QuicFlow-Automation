# pages/base_page.py
"""
BasePage — the parent class for every Quicflow page object.

Every page in your app (LoginPage, MappingPage, etc.) will INHERIT from this.
That means they all automatically get these methods for free.

Fresher analogy:
  Think of BasePage as a "remote control template".
  Every TV remote has volume, channel, power buttons.
  BasePage gives every page: navigate, click, fill, get_text.
  Each specific page (LoginPage) adds its OWN buttons on top.
"""
from __future__ import annotations

import logging

from playwright.sync_api import Page, expect

logger = logging.getLogger(__name__)


class BasePage:
    """Parent class shared by all Quicflow page objects."""

    def __init__(self, page: Page) -> None:
        """
        Every page object receives a Playwright Page object.
        """
        self.page = page

    # ------------------------------------------------------------------ #
    #  Navigation                                                          #
    # ------------------------------------------------------------------ #

    def navigate(self, url: str) -> None:
        """
        Open a URL in the browser and wait for it to fully load.
        """
        logger.info("Navigating to: %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    # ------------------------------------------------------------------ #
    #  Interactions                                                        #
    # ------------------------------------------------------------------ #

    def click(self, locator: str) -> None:
        """
        Click an element on the page.
        """
        logger.info("Clicking: %s", locator)
        self.page.locator(locator).click()

    def fill(self, locator: str, text: str) -> None:
        """
        Clear a text field and type new text into it.
        """
        logger.info("Filling %s with %r", locator, text)
        self.page.locator(locator).fill(text)

    def select_dropdown(self, locator: str, label: str) -> None:
        """
        Select an option from a <select> dropdown by its visible text.
        """
        logger.info("Selecting %r from dropdown %s", label, locator)
        self.page.locator(locator).select_option(label=label)

    # ------------------------------------------------------------------ #
    #  Reading Values                                                      #
    # ------------------------------------------------------------------ #

    def get_text(self, locator: str) -> str:
        """
        Read the visible text of an element.
        """
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator: str) -> bool:
        """
        Check if an element is currently visible on the page.
        """
        return self.page.locator(locator).is_visible()

    # ------------------------------------------------------------------ #
    #  Waiting                                                             #
    # ------------------------------------------------------------------ #

    def wait_for_text(self, locator: str, expected_text: str) -> None:
        """
        Wait until an element contains the expected text.
        """
        logger.info("Waiting for text %r in %s", expected_text, locator)
        expect(self.page.locator(locator)).to_have_text(expected_text)

    def wait_for_url(self, url_pattern: str) -> None:
        """
        Wait until the browser URL matches the given pattern.**")
        """
        logger.info("Waiting for URL pattern: %s", url_pattern)
        self.page.wait_for_url(url_pattern)
