import redis

try:
    r = redis.Redis(host='192.168.20.128', port=6379, db=0)
    r.ping()
    print("✅ Redis connected!")
except Exception as e:
    print("❌ Redis connection failed:", e)
