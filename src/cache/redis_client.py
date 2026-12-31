import redis
import os
from dotenv import load_dotenv


load_dotenv()

def get_redis():
    redis_client = redis.Redis(
        host=os.getenv("REDIS_HOST"),
        port=int(os.getenv("REDIS_PORT")),
        db=os.getenv("REDIS_DB"),
        decode_responses=True,
        protocol=2
        )
    redis_client.ping()
    return redis_client