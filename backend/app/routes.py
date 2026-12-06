import json

import redis
from flask import Blueprint, current_app, jsonify, request
from sqlalchemy import func, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from .extensions import db
from .models import Candidate, Vote

api = Blueprint("api", __name__)


def get_cache():
    redis_url = current_app.config.get("REDIS_URL")
    if not redis_url:
        return None
    try:
        client = redis.Redis.from_url(redis_url, socket_connect_timeout=1)
        client.ping()
        return client
    except redis.RedisError:
        current_app.logger.warning("Redis unavailable; serving without cache.")
        return None


@api.get("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify(status="ok", database="ok"), 200
    except SQLAlchemyError:
        current_app.logger.exception("Database health check failed.")
        return jsonify(status="error", database="unavailable"), 503


@api.get("/api/candidates")
def candidates():
    records = Candidate.query.order_by(Candidate.id.asc()).all()
    return jsonify([
        {
            "id": candidate.id,
            "name": candidate.name,
            "party": candidate.party,
            "bio": candidate.bio,
        }
        for candidate in records
    ])


@api.post("/api/votes")
def cast_vote():
    payload = request.get_json(silent=True) or {}
    voter_id = str(payload.get("voter_id", "")).strip()
    candidate_id = payload.get("candidate_id")

    if not voter_id or len(voter_id) > 100:
        return jsonify(error="A voter_id between 1 and 100 characters is required."), 400

    try:
        candidate_id = int(candidate_id)
    except (TypeError, ValueError):
        return jsonify(error="A valid candidate_id is required."), 400

    candidate = db.session.get(Candidate, candidate_id)
    if candidate is None:
        return jsonify(error="Candidate not found."), 404

    db.session.add(Vote(voter_id=voter_id, candidate_id=candidate_id))
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(error="This voter ID has already voted."), 409
    except SQLAlchemyError:
        db.session.rollback()
        current_app.logger.exception("Vote could not be saved.")
        return jsonify(error="Vote could not be saved."), 500

    cache = get_cache()
    if cache:
        try:
            cache.delete("voting:results")
        except redis.RedisError:
            current_app.logger.warning("Could not invalidate results cache.")

    return jsonify(message="Vote recorded successfully."), 201


@api.get("/api/results")
def results():
    cache = get_cache()
    if cache:
        try:
            cached = cache.get("voting:results")
            if cached:
                return jsonify(json.loads(cached))
        except (redis.RedisError, json.JSONDecodeError):
            current_app.logger.warning("Could not read results cache.")

    rows = (
        db.session.query(
            Candidate.id,
            Candidate.name,
            Candidate.party,
            func.count(Vote.id).label("vote_count"),
        )
        .outerjoin(Vote, Vote.candidate_id == Candidate.id)
        .group_by(Candidate.id)
        .order_by(Candidate.id.asc())
        .all()
    )

    total_votes = sum(row.vote_count for row in rows)
    response = {
        "total_votes": total_votes,
        "results": [
            {
                "candidate_id": row.id,
                "name": row.name,
                "party": row.party,
                "votes": row.vote_count,
                "percentage": round(
                    (row.vote_count / total_votes * 100) if total_votes else 0,
                    2,
                ),
            }
            for row in rows
        ],
    }

    if cache:
        try:
            cache.setex("voting:results", 15, json.dumps(response))
        except redis.RedisError:
            current_app.logger.warning("Could not write results cache.")

    return jsonify(response)
