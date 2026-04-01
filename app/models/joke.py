from app.extensions import db

class Joke(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(255))
