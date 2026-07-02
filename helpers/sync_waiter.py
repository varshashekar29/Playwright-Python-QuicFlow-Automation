from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from tenacity import (
    RetryError,
    retry,
    retry_if_exception_type,
    stop_after_delay,
    wait_fixed,
)

if TYPE_CHECKING:
    # Import only for type hints — avoids circular imports
    from api_clients.jira_client import JiraClient

logger = logging.getLogger(__name__)


class SyncTimeoutError(TimeoutError):
    """
    Raised when sync does not complete within the allowed time.
    This gives a much clearer error than a generic timeout exception
    """
    pass


def wait_for_summary_in_destination(
    destination_client: "JiraClient",
    destination_project_key: str,
    expected_summary: str,
    timeout_seconds: int = 60,
    poll_interval_seconds: int = 3,
) -> dict:
    """
    Poll destination Jira until an issue with the expected summary appears.
    """

    jql = (
        f'project = "{destination_project_key}" '
        f'AND summary ~ "{expected_summary}" '
        f'ORDER BY created DESC'
    )

    logger.info(
        " Waiting for sync → project=%s | summary=%r | timeout=%ds | poll=%ds",
        destination_project_key,
        expected_summary,
        timeout_seconds,
        poll_interval_seconds,
    )

    @retry(
        stop=stop_after_delay(timeout_seconds),
        wait=wait_fixed(poll_interval_seconds),
        retry=retry_if_exception_type(ValueError),
        reraise=False,
    )
    def _poll() -> dict:
        """
        One polling attempt. Returns the issue if found, raises ValueError if not.
        Tenacity will automatically re-call this function until success or timeout.
        """
        issues = destination_client.search_issues(
            jql=jql,
            fields=["summary", "status", "issuetype"],
        )
        if not issues:
            logger.debug("  → Not yet synced. Retrying in %ds...", poll_interval_seconds)
            raise ValueError("No issues found in destination yet")

    
        for issue in issues:
            if issue["fields"]["summary"] == expected_summary:
                logger.info(
                    "  ✓ Sync complete! Found %s in %s",
                    issue["key"],
                    destination_project_key,
                )
                return issue

        logger.debug("  → Issues found but no exact summary match yet. Retrying...")
        raise ValueError("Fuzzy match found but no exact summary match yet")

    # -----------------------------------------------------------------------
    # Run the polling loop
    # -----------------------------------------------------------------------
    try:
        return _poll()

    except RetryError:
        # tenacity raises RetryError when it gives up (timeout reached)
        raise SyncTimeoutError(
            f"\n Sync did not complete within {timeout_seconds}s."
            f"\n   Expected summary {expected_summary!r}"
            f"\n   to appear in destination project {destination_project_key!r}"
            f"\n\n   Debug steps:"
            f"\n   1. Check Quicflow Reporting page → filter by your source issue key"
            f"\n   2. Verify the connection"
            f"\n   3. Verify Summary (summary) is mapped in Field Mapping"
            f"\n   4. Check if webhook is registered in source Jira Settings → Webhooks"
        )
