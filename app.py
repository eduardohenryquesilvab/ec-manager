
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SECRET_KEY'] = os.getenv("SECRET_KEY", "change_this_secret")
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL", "sqlite:///local.db")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Health(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(50))

@app.route("/")
def home():
    return "<h1>EC Manager V1.0 Online 🚀</h1><p>Sistema rodando no Railway com sucesso.</p>"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000)
