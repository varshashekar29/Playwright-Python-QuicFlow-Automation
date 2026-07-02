# pages/connections_page.py
from __future__ import annotations

import logging

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class ConnectionPage(BasePage):

    def open(self) -> None:
        self.page.get_by_role("link", name="Connections").click()

    def create_connection(
        self,
        connection_name: str,
        region: str,
        source_app_type: str,
        source_url: str,
        source_email: str,
        source_api_token: str,
        dest_app_type: str,
        dest_url: str,
        dest_email: str,
        dest_api_token: str,
    ) -> None:
        self._start_new_connection(connection_name, region)
        self._fill_source(source_app_type, source_url, source_email, source_api_token)
        self._fill_destination(dest_app_type, dest_url, dest_email, dest_api_token)
        self.page.get_by_role("button", name="Save Connection").click()

    def _start_new_connection(self, name: str, region: str) -> None:
        self.page.get_by_role("button", name="Add Connection +").click()
        self.page.get_by_role("textbox", name="Enter Connection Name").fill(name)
        self.page.get_by_text("Select Region").click()
        self.page.get_by_role("option", name=region).click()

    def _fill_source(self, app_type: str, url: str, email: str, api_token: str) -> None:
        self.page.locator(".select__input-container").first.click()
        self.page.get_by_role("option", name=app_type).click()
        self.page.get_by_placeholder("https://your-domain.atlassian.net").fill(url)
        self.page.get_by_placeholder("Enter your Jira email").fill(email)
        self.page.get_by_placeholder("Enter Jira API token").fill(api_token)
        self.page.get_by_role("button", name="Test Connection").click()

    def _fill_destination(self, app_type: str, url: str, email: str, api_token: str) -> None:
        self.page.locator(".select__input-container").nth(1).click()
        self.page.get_by_role("option", name=app_type).click()
        dest = self.page.locator("form").filter(has_text="Destination")
        dest.get_by_placeholder("https://your-domain.atlassian.net").fill(url)
        dest.get_by_placeholder("Enter your Jira email").fill(email)
        dest.get_by_placeholder("Enter Jira API token").fill(api_token)
        self.page.get_by_role("button", name="Test Connection").nth(1).click()

    def is_connection_visible(self, connection_name: str) -> bool:
        """Returns True if the connection name appears in the connections list."""
        return self.page.get_by_text(connection_name, exact=True).is_visible()

    def open_connection_config(self) -> None:
        self.page.locator("td:nth-child(5) > .tss-1qtl85h-MUIDataTableBodyCell-root").first.click()
        self.page.get_by_text("Configure").click()
