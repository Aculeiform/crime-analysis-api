from flask import Blueprint, request, jsonify
from datetime import datetime
from crime_api.services.incident_service import (
    create_incident,
    get_all_incidents
)


incidents_bp = Blueprint("incidents", __name__)


def incident_to_dict(incident):
    return {
        "id": incident.id,
        "incident_number": incident.incident_number,
        "offense": incident.offense,
        "category": incident.category,
        "occurred_at": incident.occurred_at.isoformat(),
        "reported_at": (
            incident.reported_at.isoformat()
            if incident.reported_at else None
        ),
        "district": incident.district,
        "latitude": incident.latitude,
        "longitude": incident.longitude
    }


@incidents_bp.post("/incidents")
def add_incident():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    required_fields = [
        "incident_number",
        "offense",
        "occurred_at"
    ]

    for field in required_fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            return jsonify({"error": f"{field} is required"}), 400

    try:
        occurred_at = datetime.fromisoformat(data["occurred_at"])

        reported_at = (
            datetime.fromisoformat(data["reported_at"])
            if data.get("reported_at") else None
        )

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid datetime format"}), 400

    incident_data = {
        "incident_number": data["incident_number"],
        "offense": data["offense"],
        "category": data.get("category"),
        "occurred_at": occurred_at,
        "reported_at": reported_at,
        "district": data.get("district"),
        "latitude": data.get("latitude"),
        "longitude": data.get("longitude")
    }

    incident = create_incident(incident_data)

    return jsonify(incident_to_dict(incident)), 201


@incidents_bp.get("/incidents")
def list_incidents():
    incidents = get_all_incidents()

    return jsonify([
        incident_to_dict(incident)
        for incident in incidents
    ]), 200