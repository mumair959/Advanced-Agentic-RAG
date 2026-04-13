import redis
import json

r = redis.Redis(host="localhost", port=6379, db=1, decode_responses=True)

def get_history(user_id):
    data = r.get(f"history:{user_id}")
    return json.loads(data) if data else []

def save_message(user_id, role, content):
    history = get_history(user_id)
    history.append({"role": role, "content": content})
    history = history[-10:]
    r.set(f"history:{user_id}", json.dumps(history))