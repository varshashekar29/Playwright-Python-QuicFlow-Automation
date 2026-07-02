from __future__ import annotations
import logging
from typing import Any
import requests
from requests import Response, Session

logger = logging.getLogger(__name__)


class BaseAPIClient:
    """
    Handles authentication, headers, and error formatting for all API calls.
    """

    def __init__(
        self,
        base_url: str,
        email: str,
        api_token: str,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        """
        Set up the HTTP session once and reuse it across all requests.
        """
    
        self.base_url = base_url.rstrip("/")
        self._session = Session()
        self._session.auth = (email, api_token)
        self._session.headers.update(
            {
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

        if extra_headers:
            self._session.headers.update(extra_headers)

    # ------------------------------------------------------------------ #
    #  HTTP Methods                                                        #
    # ------------------------------------------------------------------ #

    def get(self, path: str, params: dict[str, Any] | None = None) -> Response:
        """Send a GET request (fetch data)."""
        response = self._session.get(self._build_url(path), params=params)
        self._check_response(response)
        return response

    def post(self, path: str, payload: dict[str, Any]) -> Response:
        """Send a POST request (create data)."""
        response = self._session.post(self._build_url(path), json=payload)
        self._check_response(response)
        return response

    def put(self, path: str, payload: dict[str, Any]) -> Response:
        """Send a PUT request (update data)."""
        response = self._session.put(self._build_url(path), json=payload)
        self._check_response(response)
        return response

    def delete(self, path: str) -> Response:
        """Send a DELETE request (remove data)."""
        response = self._session.delete(self._build_url(path))
        # DELETE returns 204 (No Content) on success — that's fine, not an error
        if response.status_code not in (200, 204):
            self._check_response(response)
        return response
    



















































































    # ------------------------------------------------------------------ #
    #  Private Helpers                                                     #
    # ------------------------------------------------------------------ #

    def _build_url(self, path: str) -> str:
        """Combine base URL + path into a full URL."""
        return f"{self.base_url}/{path.lstrip('/')}"

    @staticmethod
    def _check_response(response: Response) -> None:
        """
        If the response is an error (4xx or 5xx), raise an exception
        with a message that tells you EXACTLY what went wrong.

        Without this, requests gives you "HTTPError: 400 Bad Request" — useless.
        With this, you get the full Jira error message from the response body.
        """
        if not response.ok:
            raise requests.HTTPError(
                f"\nHTTP {response.status_code} ← {response.request.method} {response.url}"
                f"\nError response: {response.text[:1000]}",
                response=response,
            )
    