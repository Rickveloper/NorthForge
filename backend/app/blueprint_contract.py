import copy
import re

from .mock_blueprint import build_mock_blueprint

ALLOWED_RISK_IMPACTS = {"Low", "Medium", "High"}
ALLOWED_ACTION_STATUSES = {"Next", "This week", "Later"}

BLUEPRINT_JSON_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "businessTitle",
        "idea",
        "summary",
        "context",
        "metrics",
        "opportunityScore",
        "recommendation",
        "budgetPlan",
        "pricingPackages",
        "customerPlan",
        "launchPlan",
        "risks",
        "personalizedRecommendations",
        "actionItems",
    ],
    "properties": {
        "businessTitle": {"type": "string"},
        "idea": {"type": "string"},
        "summary": {"type": "string"},
        "context": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["label", "value"],
                "properties": {
                    "label": {"type": "string"},
                    "value": {"type": "string"},
                },
            },
        },
        "metrics": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["label", "value", "detail"],
                "properties": {
                    "label": {"type": "string"},
                    "value": {"type": "string"},
                    "detail": {"type": "string"},
                },
            },
        },
        "opportunityScore": {
            "type": "object",
            "additionalProperties": False,
            "required": ["score", "label", "verdict", "breakdown"],
            "properties": {
                "score": {"type": "integer"},
                "label": {"type": "string"},
                "verdict": {"type": "string"},
                "breakdown": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["label", "score", "max", "reason"],
                        "properties": {
                            "label": {"type": "string"},
                            "score": {"type": "integer"},
                            "max": {"type": "integer"},
                            "reason": {"type": "string"},
                        },
                    },
                },
            },
        },
        "recommendation": {
            "type": "object",
            "additionalProperties": False,
            "required": ["title", "text"],
            "properties": {
                "title": {"type": "string"},
                "text": {"type": "string"},
            },
        },
        "budgetPlan": {
            "type": "object",
            "additionalProperties": False,
            "required": ["total", "reserve", "items", "dontBuyYet"],
            "properties": {
                "total": {"type": "number"},
                "reserve": {"type": "number"},
                "items": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["item", "cost", "priority", "reason"],
                        "properties": {
                            "item": {"type": "string"},
                            "cost": {"type": "string"},
                            "priority": {"type": "string"},
                            "reason": {"type": "string"},
                        },
                    },
                },
                "dontBuyYet": {"type": "array", "items": {"type": "string"}},
            },
        },
        "pricingPackages": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "price", "bestFor", "includes", "rule"],
                "properties": {
                    "name": {"type": "string"},
                    "price": {"type": "string"},
                    "bestFor": {"type": "string"},
                    "includes": {"type": "array", "items": {"type": "string"}},
                    "rule": {"type": "string"},
                },
            },
        },
        "customerPlan": {
            "type": "object",
            "additionalProperties": False,
            "required": ["target", "expectedRevenue", "steps", "script"],
            "properties": {
                "target": {"type": "string"},
                "expectedRevenue": {"type": "string"},
                "steps": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["range", "title", "action", "outcome"],
                        "properties": {
                            "range": {"type": "string"},
                            "title": {"type": "string"},
                            "action": {"type": "string"},
                            "outcome": {"type": "string"},
                        },
                    },
                },
                "script": {"type": "string"},
            },
        },
        "launchPlan": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["day", "title", "actions"],
                "properties": {
                    "day": {"type": "string"},
                    "title": {"type": "string"},
                    "actions": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "risks": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["title", "impact", "guidance"],
                "properties": {
                    "title": {"type": "string"},
                    "impact": {"type": "string", "enum": ["Low", "Medium", "High"]},
                    "guidance": {"type": "string"},
                },
            },
        },
        "personalizedRecommendations": {
            "type": "array",
            "items": {"type": "string"},
        },
        "actionItems": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["label", "status"],
                "properties": {
                    "label": {"type": "string"},
                    "status": {"type": "string", "enum": ["Next", "This week", "Later"]},
                },
            },
        },
    },
}


def normalize_inputs(payload):
    discovery = payload.get("discovery") if isinstance(payload.get("discovery"), dict) else {}

    return {
        "idea": clean_text(payload.get("idea"), ""),
        "location": clean_text(payload.get("location", discovery.get("location")), ""),
        "budget": clean_text(payload.get("budget", discovery.get("budget")), ""),
        "equipment": clean_text(payload.get("equipment", discovery.get("equipment")), ""),
        "commitment": clean_text(payload.get("commitment", discovery.get("commitment")), ""),
        "experienceLevel": clean_text(
            payload.get("experienceLevel", discovery.get("experienceLevel")),
            "",
        ),
    }


def validate_generation_request(payload):
    if not isinstance(payload, dict):
        return None, "Request body must be a JSON object."

    inputs = normalize_inputs(payload)
    if not inputs["idea"]:
        return None, "Business idea is required."

    return inputs, None


def normalize_blueprint(raw_blueprint, inputs):
    fallback = build_mock_blueprint(inputs)
    source = raw_blueprint if isinstance(raw_blueprint, dict) else {}
    normalized_score = normalize_opportunity_score(
        source.get("opportunityScore"),
        fallback["opportunityScore"],
    )

    return {
        "businessTitle": clean_text(source.get("businessTitle"), fallback["businessTitle"]),
        "idea": clean_text(source.get("idea"), inputs.get("idea") or fallback["idea"]),
        "summary": clean_text(source.get("summary"), fallback["summary"]),
        "context": fallback["context"],
        "metrics": normalize_metrics(source.get("metrics"), fallback["metrics"], normalized_score),
        "opportunityScore": normalized_score,
        "recommendation": normalize_recommendation(
            source.get("recommendation"),
            fallback["recommendation"],
        ),
        "budgetPlan": normalize_budget_plan(source.get("budgetPlan"), fallback["budgetPlan"]),
        "pricingPackages": normalize_pricing_packages(
            source.get("pricingPackages"),
            fallback["pricingPackages"],
        ),
        "customerPlan": normalize_customer_plan(
            source.get("customerPlan"),
            fallback["customerPlan"],
        ),
        "launchPlan": normalize_launch_plan(source.get("launchPlan"), fallback["launchPlan"]),
        "risks": normalize_risks(source.get("risks"), fallback["risks"]),
        "personalizedRecommendations": clean_text_list(
            source.get("personalizedRecommendations"),
            fallback["personalizedRecommendations"],
            min_items=3,
        ),
        "actionItems": normalize_action_items(source.get("actionItems"), fallback["actionItems"]),
    }


def normalize_metrics(raw_metrics, fallback_metrics, normalized_score):
    metrics = []
    for index, fallback_item in enumerate(fallback_metrics):
        raw_item = get_list_item(raw_metrics, index)
        metrics.append(
            {
                "label": clean_text(raw_item.get("label") if raw_item else None, fallback_item["label"]),
                "value": clean_text(raw_item.get("value") if raw_item else None, fallback_item["value"]),
                "detail": clean_text(
                    raw_item.get("detail") if raw_item else None,
                    fallback_item["detail"],
                ),
            }
        )

    metrics[0]["value"] = str(normalized_score["score"])
    return metrics


def normalize_opportunity_score(raw_score, fallback_score):
    raw_score = raw_score if isinstance(raw_score, dict) else {}
    score = clamp_integer(raw_score.get("score"), fallback_score["score"], 0, 100)

    return {
        "score": score,
        "label": clean_text(raw_score.get("label"), fallback_score["label"]),
        "verdict": clean_text(raw_score.get("verdict"), fallback_score["verdict"]),
        "breakdown": normalize_score_breakdown(
            raw_score.get("breakdown"),
            fallback_score["breakdown"],
        ),
    }


def normalize_score_breakdown(raw_breakdown, fallback_breakdown):
    rows = []
    for index, fallback_item in enumerate(fallback_breakdown):
        raw_item = get_list_item(raw_breakdown, index)
        max_score = clamp_integer(raw_item.get("max") if raw_item else None, fallback_item["max"], 1, 100)
        rows.append(
            {
                "label": clean_text(raw_item.get("label") if raw_item else None, fallback_item["label"]),
                "score": clamp_integer(
                    raw_item.get("score") if raw_item else None,
                    fallback_item["score"],
                    0,
                    max_score,
                ),
                "max": max_score,
                "reason": clean_text(raw_item.get("reason") if raw_item else None, fallback_item["reason"]),
            }
        )
    return rows


def normalize_recommendation(raw_recommendation, fallback_recommendation):
    raw_recommendation = raw_recommendation if isinstance(raw_recommendation, dict) else {}
    return {
        "title": clean_text(raw_recommendation.get("title"), fallback_recommendation["title"]),
        "text": clean_text(raw_recommendation.get("text"), fallback_recommendation["text"]),
    }


def normalize_budget_plan(raw_budget_plan, fallback_budget_plan):
    raw_budget_plan = raw_budget_plan if isinstance(raw_budget_plan, dict) else {}
    items = []

    for index, fallback_item in enumerate(fallback_budget_plan["items"]):
        raw_item = get_list_item(raw_budget_plan.get("items"), index)
        items.append(
            {
                "item": clean_text(raw_item.get("item") if raw_item else None, fallback_item["item"]),
                "cost": clean_text(raw_item.get("cost") if raw_item else None, fallback_item["cost"]),
                "priority": clean_text(
                    raw_item.get("priority") if raw_item else None,
                    fallback_item["priority"],
                ),
                "reason": clean_text(raw_item.get("reason") if raw_item else None, fallback_item["reason"]),
            }
        )

    return {
        "total": non_negative_number(raw_budget_plan.get("total"), fallback_budget_plan["total"]),
        "reserve": non_negative_number(raw_budget_plan.get("reserve"), fallback_budget_plan["reserve"]),
        "items": items,
        "dontBuyYet": clean_text_list(
            raw_budget_plan.get("dontBuyYet"),
            fallback_budget_plan["dontBuyYet"],
            min_items=3,
        ),
    }


def normalize_pricing_packages(raw_packages, fallback_packages):
    packages = []
    for index, fallback_item in enumerate(fallback_packages):
        raw_item = get_list_item(raw_packages, index)
        packages.append(
            {
                "name": clean_text(raw_item.get("name") if raw_item else None, fallback_item["name"]),
                "price": clean_text(raw_item.get("price") if raw_item else None, fallback_item["price"]),
                "bestFor": clean_text(
                    raw_item.get("bestFor") if raw_item else None,
                    fallback_item["bestFor"],
                ),
                "includes": clean_text_list(
                    raw_item.get("includes") if raw_item else None,
                    fallback_item["includes"],
                    min_items=2,
                ),
                "rule": clean_text(raw_item.get("rule") if raw_item else None, fallback_item["rule"]),
            }
        )
    return packages


def normalize_customer_plan(raw_customer_plan, fallback_customer_plan):
    raw_customer_plan = raw_customer_plan if isinstance(raw_customer_plan, dict) else {}
    steps = []

    for index, fallback_item in enumerate(fallback_customer_plan["steps"]):
        raw_item = get_list_item(raw_customer_plan.get("steps"), index)
        steps.append(
            {
                "range": clean_text(raw_item.get("range") if raw_item else None, fallback_item["range"]),
                "title": clean_text(raw_item.get("title") if raw_item else None, fallback_item["title"]),
                "action": clean_text(raw_item.get("action") if raw_item else None, fallback_item["action"]),
                "outcome": clean_text(
                    raw_item.get("outcome") if raw_item else None,
                    fallback_item["outcome"],
                ),
            }
        )

    return {
        "target": clean_text(raw_customer_plan.get("target"), fallback_customer_plan["target"]),
        "expectedRevenue": clean_text(
            raw_customer_plan.get("expectedRevenue"),
            fallback_customer_plan["expectedRevenue"],
        ),
        "steps": steps,
        "script": clean_text(raw_customer_plan.get("script"), fallback_customer_plan["script"]),
    }


def normalize_launch_plan(raw_launch_plan, fallback_launch_plan):
    plan = []
    for index, fallback_item in enumerate(fallback_launch_plan):
        raw_item = get_list_item(raw_launch_plan, index)
        plan.append(
            {
                "day": clean_text(raw_item.get("day") if raw_item else None, fallback_item["day"]),
                "title": clean_text(raw_item.get("title") if raw_item else None, fallback_item["title"]),
                "actions": clean_text_list(
                    raw_item.get("actions") if raw_item else None,
                    fallback_item["actions"],
                    min_items=2,
                ),
            }
        )
    return plan


def normalize_risks(raw_risks, fallback_risks):
    risks = []
    for index, fallback_item in enumerate(fallback_risks):
        raw_item = get_list_item(raw_risks, index)
        impact = clean_text(raw_item.get("impact") if raw_item else None, fallback_item["impact"])
        if impact not in ALLOWED_RISK_IMPACTS:
            impact = fallback_item["impact"]

        risks.append(
            {
                "title": clean_text(raw_item.get("title") if raw_item else None, fallback_item["title"]),
                "impact": impact,
                "guidance": clean_text(
                    raw_item.get("guidance") if raw_item else None,
                    fallback_item["guidance"],
                ),
            }
        )
    return risks


def normalize_action_items(raw_action_items, fallback_action_items):
    action_items = []
    for index, fallback_item in enumerate(fallback_action_items):
        raw_item = get_list_item(raw_action_items, index)
        status = clean_text(raw_item.get("status") if raw_item else None, fallback_item["status"])
        if status not in ALLOWED_ACTION_STATUSES:
            status = fallback_item["status"]

        action_items.append(
            {
                "label": clean_text(raw_item.get("label") if raw_item else None, fallback_item["label"]),
                "status": status,
            }
        )
    return action_items


def get_list_item(items, index):
    if isinstance(items, list) and index < len(items) and isinstance(items[index], dict):
        return items[index]
    return None


def clean_text(value, fallback):
    if value is None:
        return fallback
    if isinstance(value, (int, float)):
        value = str(value)
    if not isinstance(value, str):
        return fallback

    cleaned = value.replace("\x00", "").strip()
    return cleaned or fallback


def clean_text_list(values, fallback, min_items=1):
    if not isinstance(values, list):
        return copy.deepcopy(fallback)

    cleaned_values = [clean_text(value, "") for value in values]
    cleaned_values = [value for value in cleaned_values if value]

    if len(cleaned_values) < min_items:
        return copy.deepcopy(fallback)

    return cleaned_values


def clamp_integer(value, fallback, minimum, maximum):
    try:
        parsed_value = int(round(float(value)))
    except (TypeError, ValueError):
        parsed_value = fallback

    return max(minimum, min(maximum, parsed_value))


def non_negative_number(value, fallback):
    if isinstance(value, str):
        match = re.search(r"\d+(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?", value)
        value = match.group(0).replace(",", "") if match else value

    try:
        parsed_value = float(value)
    except (TypeError, ValueError):
        parsed_value = fallback

    return max(0, parsed_value)
