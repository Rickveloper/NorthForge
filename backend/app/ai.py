import json
import os
import urllib.error
import urllib.request

from .blueprint_contract import normalize_blueprint
from .mock_blueprint import build_mock_blueprint
from .prompt import build_blueprint_messages, build_blueprint_response_format

OPENAI_RESPONSES_URL = "https://api.openai.com/v1/responses"


class BlueprintGenerationError(Exception):
    pass


def generate_blueprint(inputs):
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return build_mock_blueprint(inputs)

    raw_blueprint = request_openai_blueprint(api_key, inputs)
    return normalize_blueprint(raw_blueprint, inputs)


def request_openai_blueprint(api_key, inputs):
    model = os.environ.get("OPENAI_MODEL", "gpt-4.1-mini")
    request_body = {
        "model": model,
        "input": build_blueprint_messages(inputs),
        "text": {
            "format": build_blueprint_response_format(),
        },
        "max_output_tokens": 5000,
    }
    request_data = json.dumps(request_body).encode("utf-8")
    request = urllib.request.Request(
        OPENAI_RESPONSES_URL,
        data=request_data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            response_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        error_body = error.read().decode("utf-8", errors="replace")
        raise BlueprintGenerationError(
            f"OpenAI request failed with status {error.code}: {error_body}"
        ) from error
    except urllib.error.URLError as error:
        raise BlueprintGenerationError("OpenAI request could not be completed.") from error

    try:
        response_json = json.loads(response_body)
    except json.JSONDecodeError as error:
        raise BlueprintGenerationError("OpenAI returned invalid JSON.") from error

    output_text = extract_output_text(response_json)

    try:
        return json.loads(output_text)
    except json.JSONDecodeError as error:
        raise BlueprintGenerationError("OpenAI blueprint output was not valid JSON.") from error


def extract_output_text(response_json):
    if isinstance(response_json.get("output_text"), str):
        return response_json["output_text"]

    for output_item in response_json.get("output", []):
        for content_item in output_item.get("content", []):
            if content_item.get("type") in {"output_text", "text"}:
                text = content_item.get("text")
                if isinstance(text, str) and text.strip():
                    return text

    raise BlueprintGenerationError("OpenAI response did not include output text.")
