from __future__ import annotations

import logging
import os

from playwright.sync_api import Page

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open(self) -> None:
        url = os.getenv("QUICFLOW_LOGIN_URL")
        self.navigate(url)

    def login(self, username: str, password: str) -> None:
        logger.info("Logging in as: %s", username)
        self.page.get_by_role("textbox", name="Username:").fill(username)
        self.page.get_by_role("textbox", name="Password").fill(password)
        self.page.get_by_role("button", name="Login").click()
        self.page.get_by_role("button", name="Launch").first.wait_for(timeout=15000)
        logger.info("Credentials accepted — org selection screen ready")

    def select_org(self) -> None:
        logger.info("Selecting organisation")
        self.page.get_by_role("button", name="Launch").nth(1).click()
        self.page.wait_for_url("**/dashboard**", timeout=15000)
        self.page.wait_for_url("**/dashboard**", timeout=15000)

        logger.info("Organisation selected — now on connections page")
