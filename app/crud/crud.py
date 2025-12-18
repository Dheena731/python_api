import json
from sqlalchemy.orm import Session
from db.models import User
from core.redis import redis_client

CACHE_TTL = 300  # 5 minutes

def get_user(db: Session, user_id: int):
    cache_key = f"user:{user_id}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None

    data = {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }

    redis_client.setex(cache_key, CACHE_TTL, json.dumps(data))
    return data


def create_user(db: Session, name: str, email: str):
    user = User(name=name, email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user_id: int, name: str | None, email: str | None):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None

    if name:
        user.name = name
    if email:
        user.email = email

    db.commit()
    redis_client.delete(f"user:{user_id}")
    return user


def delete_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return False

    db.delete(user)
    db.commit()
    redis_client.delete(f"user:{user_id}")
    return True
