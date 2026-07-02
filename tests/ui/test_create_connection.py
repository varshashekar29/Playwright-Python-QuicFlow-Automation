# tests/ui/test_create_connection.py
from __future__ import annotations

import logging
import os

import pytest

from pages.connections_page import ConnectionPage

logger = logging.getLogger(__name__)


class TestCreateConnection:

    def test_create_connection(self, logged_in_page) -> None:
        connection = ConnectionPage(logged_in_page)
        connection.open()
        connection_name=os.getenv("QUICFLOW_CONNECTION_NAME")
        connection.create_connection(
            connection_name=connection_name,
            region=os.getenv("QUICFLOW_CONNECTION_REGION"),
            source_app_type=os.getenv("SOURCE_APP_TYPE"),
            source_url=os.getenv("SOURCE_JIRA_URL"),
            source_email=os.getenv("SOURCE_JIRA_EMAIL"),
            source_api_token=os.getenv("SOURCE_JIRA_API_TOKEN"),
            dest_app_type=os.getenv("DEST_APP_TYPE"),
            dest_url=os.getenv("DEST_JIRA_URL"),
            dest_email=os.getenv("DEST_JIRA_EMAIL"),
            dest_api_token=os.getenv("DEST_JIRA_API_TOKEN"),
        )
        assert connection.is_connection_visible(connection_name), (f"Connection '{connection_name}' was not found in the connections list after creation")
        logger.info("✅ PASS: Connection '%s' is visible in the list", connection_name)


