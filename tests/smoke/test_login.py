# tests/smoke/test_login.py
from playwright.sync_api import Page


class TestLogin:

    def test_login_redirects_to_connections(self, logged_in_page: Page) -> None:
        """
        GIVEN  valid Quicflow credentials in .env
        WHEN   login is performed
        THEN   browser lands on the connections page
        """
        assert "connections" in logged_in_page.url, (
            f"Expected URL to contain 'connections' after login, "
            f"got: {logged_in_page.url}"
        )
