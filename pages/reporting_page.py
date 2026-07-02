from __future__ import annotations
import logging
import os
from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.login_page import LoginPage


logger = logging.getLogger(__name__)
login = LoginPage(page)

class ReportingPage(BasePage,LoginPage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    login.login()
    login.select_org()


