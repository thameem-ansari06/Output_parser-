from app import db
db.create_all()
class ExtractedData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.String(10))
    email = db.Column(db.String(120))
    city = db.Column(db.String(100))