from flask import Flask
from flask_cors import CORS

from .config import Config
from .extensions import db
from .routes import api


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})

    app.register_blueprint(api)

    with app.app_context():
        db.create_all()
        seed_candidates()

    return app


def seed_candidates():
    from .models import Candidate

    if Candidate.query.count() == 0:
        db.session.add_all([
            Candidate(
                name="Alex Morgan",
                party="Progress Team",
                bio="Focused on education and community development.",
            ),
            Candidate(
                name="Jordan Lee",
                party="Future Alliance",
                bio="Focused on technology and public services.",
            ),
            Candidate(
                name="Taylor Smith",
                party="Independent",
                bio="Focused on transparency and local initiatives.",
            ),
        ])
        db.session.commit()
