"""
F1 - Two Pages

Make a Flask app with two pages:
- "/" shows a home page.
- "/about" shows an about page.
Each page should have a link to the other one.

Build the routes in the same file, so the whole app is in app.py.

Your turn: make it yours. Change the text so the file shows YOUR work
(your name, your interests, your favourite things). The grader will
look for a link between the two pages AND something that is not in
the starter code.

Run it with: python app.py
Then open: http://127.0.0.1:8000 and http://127.0.0.1:8000/about
"""
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return '<h1>Hello, I am Dhanyasri!</h1><p>Welcome to my first Flask page. I love learning Python and building fun projects.</p><a href="/about">Go to About Page</a>'

@app.route("/about")
def about():
    return '<h1>About Me - Dhanyasri</h1><p>I am learning Flask and Python. My favourite things are coding, music and drawing.</p><a href="/">Back to Home</a>'

if __name__ == "__main__":
    app.run(debug=True)