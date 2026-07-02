from __future__ import annotations

def build_adf_paragragh(text:str) -> dict:
    """Wraps plain text in Atlassian Document Format (ADF) for Jira description fields."""
    return{
            {
        "type": "doc",
        "version": 1,
        "content": [
            {
                "type": "paragraph",
                "content": [
                    {
                        "type": "text",
                        "text": text
                    }
                ]
            }
        ]
    }
}

def extract_text_from_adf(adf: dict) -> str:
    """Extracts plain text from an ADF document returned by Jira API."""
    texts = []
    for block in adf.get("content", []):
        for inline in block.get("content", []):
            if inline.get("type") == "text":
                texts.append(inline.get("text", ""))
    return "".join(texts)

