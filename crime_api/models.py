from crime_api.extensions import db

class Incident(db.Model):
    __tablename__ = "incidents"

    id = db.Column(db.Integer, primary_key=True)
    incident_number = db.Column(db.String(50), nullable=False)
    offense = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100), nullable=True)
    occurred_at = db.Column(db.DateTime, nullable=False)
    reported_at = db.Column(db.DateTime, nullable=True)
    district = db.Column(db.String(50), nullable=True)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)