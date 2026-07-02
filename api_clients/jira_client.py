from __future__ import annotations
import logging
from typing import Any
from api_clients.base_client import BaseAPIClient

logger = logging.getLogger(__name__)


class JiraClient(BaseAPIClient):
    """
    Jira-specific API client.
    """
    _API = "/rest/api/3" 
    
    # ------------------------------------------------------------------ #
    #  Create                                                              
    # ------------------------------------------------------------------ #

    def create_issue(
        self,
        project_key: str,
        issue_type: str,
        summary: str,
        extra_fields: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Create a new Jira issue.
        """
        payload: dict[str, Any] = {
            "fields": {
                "project": {"key": project_key},
                "issuetype": {"name": issue_type},
                "summary": summary,
            }
        }

        if extra_fields:
            payload["fields"].update(extra_fields)

        response = self.post(f"{self._API}/issue", payload)
        created = response.json()

        logger.info(
            "Created %s issue '%s' in project %s → key=%s",
            issue_type, summary, project_key, created["key"]
        )
        return created

    # ------------------------------------------------------------------ #
    #  Read                                                                
    # ------------------------------------------------------------------ #

    def get_issue(
        self,
        issue_key: str,
        fields: list[str] | None = None,
    ) -> dict[str, Any]:
        """
        Fetch a single Jira issue by its key.
        """
        params: dict[str, Any] = {}
        if fields:
            params["fields"] = ",".join(fields)

        response = self.get(f"{self._API}/issue/{issue_key}", params=params)
        return response.json()

    def search_issues(
        self,
        jql: str,
        fields: list[str] | None = None,
        max_results: int = 50,
    ) -> list[dict[str, Any]]:
        """
        Search for issues using JQL (Jira Query Language).
        """
        payload: dict[str, Any] = {
            "jql": jql,
            "maxResults": max_results,
        }
        if fields:
            payload["fields"] = fields

        response = self.post(f"{self._API}/search/jql", payload)
        data = response.json()

        issues: list[dict[str, Any]] = data.get("issues", [])
        logger.debug("JQL '%s' returned %d issues", jql, len(issues))
        return issues

       # ------------------------------------------------------------------ #
    #  Update                                                           #
    # ------------------------------------------------------------------ #

    def update_issue(self, issue_key: str,fields: dict) -> None:
        "Updating the issue"
        self.put(
            f"{self._API}/issue/{issue_key}",
            {"fields": fields})
        logger.info("Updated issue %s fields -> %s",issue_key,list(fields.keys()))

    # ------------------------------------------------------------------ #
    #  Delete                                                              #
    # ------------------------------------------------------------------ #

    def delete_issue(self, issue_key: str) -> None:
        """
        Permanently delete a Jira issue.
        """
        self.delete(f"{self._API}/issue/{issue_key}")
        logger.info("Deleted issue %s", issue_key)
