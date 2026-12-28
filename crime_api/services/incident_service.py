from crime_api.extensions import db
from crime_api.models import Incident


def create_incident(data):
    incident = Incident(**data)

    db.session.add(incident)
    db.session.commit()

    return incident


def get_all_incidents():
    return Incident.query.order_by(Incident.id).all()