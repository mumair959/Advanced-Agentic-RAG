import jwt
from datetime import datetime, timedelta

SECRET_KEY = "my-super-secret-key"

def create_token(user: dict):
    payload = user.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=2)
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def verify_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])