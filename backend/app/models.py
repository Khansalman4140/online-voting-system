from datetime import datetime, timezone

from .extensions import db


class Candidate(db.Model):
    __tablename__ = "candidates"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    party = db.Column(db.String(100), nullable=False, default="Independent")
    bio = db.Column(db.String(500), nullable=False, default="")
    votes = db.relationship("Vote", back_populates="candidate", lazy=True)


class Vote(db.Model):
    __tablename__ = "votes"
    __table_args__ = (
        db.UniqueConstraint("voter_id", name="uq_votes_voter_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    voter_id = db.Column(db.String(100), nullable=False)
    candidate_id = db.Column(
        db.Integer,
        db.ForeignKey("candidates.id", ondelete="RESTRICT"),
        nullable=False,
    )
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    candidate = db.relationship("Candidate", back_populates="votes")
