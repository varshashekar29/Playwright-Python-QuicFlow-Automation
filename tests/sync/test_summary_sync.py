from __future__ import annotations
import os
import logging
import uuid

import pytest

from api_clients.jira_client import JiraClient
from helpers.sync_waiter import  wait_for_summary_in_destination


logger = logging.getLogger(__name__)



SOURCE_PROJECT_KEY = os.getenv("SOURCE_JIRA_PROJECT_KEY")
SOURCE_ISSUE_TYPE  = os.getenv("SOURCE_JIRA_ISSUE_TYPE")   

DEST_PROJECT_KEY   = os.getenv("DEST_JIRA_PROJECT_KEY")    
SYNC_TIMEOUT_SECS  = 60       

def verify_summary_synced(
            destination_jira: JiraClient,
            expected_summary: str,
            ) -> dict:
    dest_issue = wait_for_summary_in_destination(
                destination_client=destination_jira,
                destination_project_key=DEST_PROJECT_KEY,
                expected_summary=expected_summary,
                timeout_seconds=SYNC_TIMEOUT_SECS,
            )
    dest_summary: str   = dest_issue["fields"]["summary"]
    assert dest_summary == expected_summary, ( 
                f"\n Summary mismatch after update sync!"
                f"\n   Expected: {expected_summary!r}"
                f"\n   Got:      {dest_summary!r}"
            )
    return dest_issue

@pytest.mark.sync                          
class TestSummarySync:
    """Tests that verify Summary field synchronization via Quicflow webhooks."""

    def test_summary_syncs_from_source_to_destination(
        self,
        source_jira: JiraClient,       # ← Auto-injected from conftest.py
        destination_jira: JiraClient,
    ) -> None:
     
        unique_id = uuid.uuid4().hex[:8]
        unique_summary = f"Summary Sync Test {unique_id}"

        # issue keys captured for logging
        source_key: str | None = None

        try:
           
            logger.info("▶ STEP 1️⃣: Creating source issue | summary=%r", unique_summary)

            source_result = source_jira.create_issue(
                project_key=SOURCE_PROJECT_KEY,
                issue_type=SOURCE_ISSUE_TYPE,
                summary=unique_summary,
            )
            source_key = source_result["key"]
            logger.info("Created: %s", source_key)

          
            logger.info(
                "▶ STEP 2️⃣: Waiting for sync | %s → %s | timeout=%ds",
                SOURCE_PROJECT_KEY,
                DEST_PROJECT_KEY,
                SYNC_TIMEOUT_SECS,
            )
            
            dest_issue = verify_summary_synced(destination_jira, unique_summary)           
          
            logger.info("▶ STEP 3️⃣ PASS: %s → %s | summary=%r synced correctly", source_key, dest_issue["key"],unique_summary)

            # ── UPDATE PHASE ──────────────────────────────────────────────────────
            logger.info("▶ STEP 4️⃣: Updating source summary")

            updated_summary = f"Summary Sync UPDATED {unique_id}"
            source_jira.update_issue(source_key, {"summary":updated_summary})
            logger.info("   Updated %s summary → %r", source_key, updated_summary)

            logger.info(
                "▶ STEP 5️⃣: Waiting for updated summary to sync | timeout=%ds",
                SYNC_TIMEOUT_SECS,
            )

            dest_issue_updated = verify_summary_synced(destination_jira, updated_summary)
            logger.info("▶ STEP 6️⃣ PASS: Updated summary %r synced correctly to %s",
                updated_summary,
                dest_issue_updated["key"],
            )


        except Exception as exc:
            logger.exception("Summary did not sync %s", exc)
            raise
















       