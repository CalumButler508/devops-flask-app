
from flask import Flask
import redis
import json
import time
import os

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(
    host=os.getenv('REDIS_HOST', 'localhost'),
    port=6379,
    decode_responses=True
)

# Home page
@app.route('/')
def home():

    data = r.get('home')

    if data is not None:
        data = json.loads(data)

        if time.time() - data['time'] <= 600:
            print("Returning cached home page")
            return data['html']

    print("Generating new home page")

    html = '<h1>Welcome to My Website!</h1><p>This is my Flask application.</p>'

    r.set('home', json.dumps({
        'html': html,
        'time': time.time()
    }))

    return html


# About page
@app.route('/about')
def about():

    data = r.get('about')

    if data is not None:
        data = json.loads(data)

        if time.time() - data['time'] <= 600:
            print("Returning cached about page")
            return data['html']

    print("Generating new about page")

    html = '<h1>About</h1><p>This is a simple Flask website.</p>'

    r.set('about', json.dumps({
        'html': html,
        'time': time.time()
    }))

    return html


# Contact page
@app.route('/contact')
def contact():

    data = r.get('contact')

    if data is not None:
        data = json.loads(data)

        if time.time() - data['time'] <= 600:
            print("Returning cached contact page")
            return data['html']

    print("Generating new contact page")

    html = '<h1>Contact</h1><p>Email: example@email.com</p>'

    r.set('contact', json.dumps({
        'html': html,
        'time': time.time()
    }))

    return html


# Run Flask
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
