
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Welcome to My Website!</h1><p>This is my Flask application.</p>'

@app.route('/about')
def about():
    return '<h1>About</h1><p>This is a simple Flask website.</p>'

@app.route('/contact')
def contact():
    return '<h1>Contact</h1><p>Email: example@email.com</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
