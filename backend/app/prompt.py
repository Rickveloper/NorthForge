import json

from .blueprint_contract import BLUEPRINT_JSON_SCHEMA


def build_blueprint_messages(inputs):
    return [
        {
            "role": "system",
            "content": (
                "You are NorthForge, an AI startup planner for practical local "
                "service businesses. Generate a premium, specific, actionable "
                "business launch blueprint. Return only valid JSON matching the "
                "provided schema. Do not include Markdown, comments, or prose "
                "outside the JSON object."
            ),
        },
        {
            "role": "user",
            "content": (
                "Create a NorthForge blueprint for these inputs:\n"
                f"{json.dumps(inputs, indent=2)}\n\n"
                "Requirements:\n"
                "- Make every recommendation visibly personalized to the inputs.\n"
                "- Use concrete numbers, tradeoffs, and first-week actions.\n"
                "- Keep advice appropriate for the stated budget, equipment, "
                "commitment, and experience level.\n"
                "- Provide exactly 4 metrics, 5 opportunity score breakdown rows, "
                "3 pricing packages, 4 first-customer steps, 7 launch days, "
                "3 to 6 risks, and 4 to 6 action items.\n"
                "- Use plain text strings only. Do not use HTML or Markdown.\n"
                "- Risk impact values must be Low, Medium, or High.\n"
                "- Action item statuses must be Next, This week, or Later.\n"
                "- The response must be a single JSON object matching this JSON Schema:\n"
                f"{json.dumps(BLUEPRINT_JSON_SCHEMA)}"
            ),
        },
    ]


def build_blueprint_response_format():
    return {
        "type": "json_schema",
        "name": "northforge_blueprint",
        "description": "A NorthForge business launch blueprint for the dashboard UI.",
        "strict": True,
        "schema": BLUEPRINT_JSON_SCHEMA,
    }
