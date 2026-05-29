import json
import re
from typing import Any, Dict


def extract_json_from_text(text: str) -> Dict[str, Any]:
    """
    Tries to safely extract JSON from model output.

    Handles:
    1. Pure JSON
    2. ```json ... ```
    3. Text before/after JSON
    """

    text = text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    code_block_match = re.search(
        r"```(?:json)?\s*(\{.*?\})\s*```",
        text,
        re.DOTALL
    )

    if code_block_match:
        try:
            return json.loads(code_block_match.group(1))
        except json.JSONDecodeError:
            pass

    first_brace = text.find("{")
    last_brace = text.rfind("}")

    if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
        possible_json = text[first_brace:last_brace + 1]
        try:
            return json.loads(possible_json)
        except json.JSONDecodeError:
            pass

    raise ValueError("Could not extract valid JSON from model response.")