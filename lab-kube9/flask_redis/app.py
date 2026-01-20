import time
import redis
from flask import Flask, make_response
import socket


app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)


def get_hit_count() -> int:
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exception.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 0
            time.sleep(0.5)


def incr_hit_count() -> int:
    return cache.incr('hits')


@app.route('/metrics')
def metrics():
    metrics = f'''
    # HELP view_count Flask-Redis-App visit counter
    # TYPE view_count counter
    view_count{{service="Flask-Redis-App"}} {get_hit_count()}
    ''' # sic double quotes in label
    response = make_response(metrics, 200)
    response.mimetype = "text/plain"
    return response


@app.route('/')
def hello():
    incr_hit_count()
    count = get_hit_count()
    return 'Hello World! New version 5! I have been seen {} times. My name is: {}\n'.format(count, socket.gethostname())
