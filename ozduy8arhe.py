# Redis set operation script
import redis

r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

try:
    r.set('my_key', 'my_value')
    print("Set my_key = my_value")
except redis.ConnectionError as e:
    print(f"Could not connect to Redis: {e}")
