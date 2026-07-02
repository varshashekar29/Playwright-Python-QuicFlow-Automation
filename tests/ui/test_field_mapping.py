from __future__ import annotations
import logging

import pytest
import time
from pages.connections_page import ConnectionPage
from pages.mapping_page import MappingPage


logger = logging.getLogger(__name__)

FIELD_MAPPINGS = [
    # Standard Jira fields
    # ("Summary (summary)",                                     "Summary (summary)"),
    # ("Description (description)",                             "Description (description)"),
    # ("Assignee (assignee)",                                   "Assignee (assignee)"),
    # ("Reporter (reporter)",                                   "Reporter (reporter)"),
    # ("Status (status)",                                       "Status (status)"),
    # ("Resolution (resolution)",                               "Resolution (resolution)"),
    # ("Fix versions (fixVersions)",                            "Fix versions (fixVersions)"),
    # ("Affects versions (versions)",                           "Affects versions (versions)"),
    # ("Labels (labels)",                                       "Labels (labels)"),
    # ("Priority (priority)",                                   "Priority (priority)"),
    # ("Due date (duedate)",                                    "Due date (duedate)"),
    # ("Original estimate (timeoriginalestimate)",               "Original estimate (timeoriginalestimate)"),
    # ("Attachment (attachment)",                               "Attachment (attachment)"),
    # ("Comment (comment)",                                     "Comment (comment)"),
    
    # Custom fields — IDs visible in name
    # ("varsha group picker single 10181 ", "varsha group picker single 10181 "),
    # ("varsha url 10179 ",                 "varsha url 10179 "),
    # ("varsha radio button 10175 ",        "varsha radio button 10175 "),
    # ("varsha checkbox 10169 ",            "varsha checkbox 10169 "),
    # ("varsha date time picker 10171 ",    "varsha date time picker 10171 "),
    # ("varsha date picker 10170 ",         "varsha date picker 10170 "),
    # ("varsha number 10173 ",              "varsha number 10173 "),

    # Custom fields — IDs unknown, verify exact dropdown text
    # ("varsha cascading component list ",  "Components (components)"),           # ← verify source ID
    # ("varsha user picker single ",        "varsha user picker single "),  # ← verify
    # ("varsha user picke(multi) ",         "varsha user picke(multi)"),   # ← verify
    # ("varsha short text ",                "varsha short text"),           # ← verify
    # ("varsha select list multiple choice ", "varsha select list multiple choice"),  # ← verify
    # ("varsha multi version picker ",      "varsha multi version picker "), # ← verify
    # ("varsha project picker ",            "varsha project picker "),       # ← verify
    ("varsha select list single ","varsha select list single (customfield_10598)"),   # ← verify
    ("varsha label (customfield_10455)",  "varsha label (customfield_10502)"),                # ← verify
]



@pytest.mark.ui
class TestFieldMapping:

    def test_add_field_mappings(self, logged_in_page) -> None:
        connection = ConnectionPage(logged_in_page)
        connection.open()
        connection.open_connection_config()

        mapping = MappingPage(logged_in_page)
        mapping.open_add_field_mapping()

        for source, dest in FIELD_MAPPINGS:
            mapping.add_field_mapping(source, dest)
            logger.info("✅ Mapped: %s → %s", source, dest)

