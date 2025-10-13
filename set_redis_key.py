import redis
import random
import string

# Generate a random filename
random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'

# Redis connection details
redis_host = 'localhost'
redis_port = 6379
redis_db = 0

# Key-value pair to set
key = 'my_key'
value = 'my_value'

# Generate the content for the random script first
script_content = f'''# Redis set operation script
import redis

r = redis.Redis(host='{redis_host}', port={redis_port}, db={redis_db}, decode_responses=True)

try:
    r.set('{key}', '{value}')
    print("Set {key} = {value}")
except redis.ConnectionError as e:
    print(f"Could not connect to Redis: {{e}}")
'''

# Save this script with the random filename
with open(random_filename, 'w') as f:
    f.write(script_content)

print(f"Generated Python script saved as '{random_filename}'.")

# Attempt to connect to Redis and set the key-value pair
try:
    r = redis.Redis(host=redis_host, port=redis_port, db=redis_db, decode_responses=True)
    r.set(key, value)
    print(f"Set key '{key}' to value '{value}' in Redis.")
except redis.ConnectionError as e:
    print(f"Could not connect to Redis server to set key-value: {e}. The generated script '{random_filename}' contains the Redis operation and can be run later when Redis is available.")
