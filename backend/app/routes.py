from flask import Blueprint, jsonify, request

from .ai import BlueprintGenerationError, generate_blueprint
from .blueprint_contract import validate_generation_request

api = Blueprint("api", __name__, url_prefix="/api")


@api.post("/generate")
def generate():
    payload = request.get_json(silent=True) or {}
    inputs, validation_error = validate_generation_request(payload)

    if validation_error:
        return jsonify({"error": "invalid_request", "message": validation_error}), 400

    try:
        blueprint = generate_blueprint(inputs)
    except BlueprintGenerationError:
        return (
            jsonify(
                {
                    "error": "generation_failed",
                    "message": (
                        "NorthForge could not generate this blueprint right now. "
                        "Please try again."
                    ),
                }
            ),
            502,
        )

    return jsonify(blueprint)
