from __future__ import annotations
import logging
import re

from playwright.sync_api import Page

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class MappingPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_add_field_mapping(self) -> None:
        self.page.get_by_test_id("MuiDataTableBodyCell-3-0").get_by_role("button").filter(has_text=re.compile(r"^$")).click()
        self.page.get_by_role("menuitem", name="Edit Record Type Mapping").click()
        self.page.get_by_test_id("MuiDataTableBodyCell-3-0").get_by_role("button").filter(has_text=re.compile(r"^$")).click()
        self.page.get_by_role("menuitem", name="Edit Field Mapping").click()

    def add_field_mapping(self, source_option: str, dest_option: str) -> None:
        self.page.locator(".select__input-container").first.click()
        self.page.locator("#react-select-10-input").fill(source_option[:4])
        self.page.get_by_role("option", name=source_option).click()
        self.page.wait_for_timeout(5000)
        self.page.locator(".select__control.css-1p2b48v-control > .select__value-container > .select__input-container").click()

        self.page.locator("#react-select-12-input").fill(dest_option[:4])
        self.page.get_by_role("option", name=dest_option).click()
        self.page.get_by_role("button", name="Add").click()
        self.page.wait_for_timeout(5000)
        logger.info("Added field mapping: %s → %s", source_option, dest_option)
