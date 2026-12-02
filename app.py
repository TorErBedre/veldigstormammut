import flask
from flask import Flask, render_template

app = flask.Flask(__name__, template_folder=".", static_folder="img", static_url_path="/img")

@app.route('/')
def front():
    return render_template('front.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == "__main__":
    app.run()