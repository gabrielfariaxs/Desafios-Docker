import os
import time
import redis
import psycopg2
from flask import Flask

app = Flask(__name__)

# Environment variables
REDIS_HOST = os.getenv('REDIS_HOST', 'redis')
DB_HOST = os.getenv('DB_HOST', 'db')
DB_NAME = os.getenv('POSTGRES_DB', 'testdb')
DB_USER = os.getenv('POSTGRES_USER', 'postgres')
DB_PASS = os.getenv('POSTGRES_PASSWORD', 'password')

@app.route('/')
def hello():
    # Connect to Redis
    r = redis.Redis(host=REDIS_HOST, port=6379, db=0)
    hits = r.incr('hits')
    
    # Connect to DB
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute('SELECT version()')
    db_version = cur.fetchone()
    cur.close()
    conn.close()

    return f"Hello! I have been seen {hits} times. DB Version: {db_version}"

if __name__ == "__main__":
    time.sleep(5) # Wait for services
    app.run(host="0.0.0.0", port=5000)
