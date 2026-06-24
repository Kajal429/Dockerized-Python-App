from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🐳 Welcome to My Flask App!</h1>
    <p>This app is running inside a Docker container</p>
    <a href="/about">About</a> | 
    <a href="/contact">Contact</a> |
    <a href="/skills">Skills</a>
    """

@app.route("/about")
def about():
    return """
    <h1>About Page</h1>
    <p>This is a containerized Flask app built with Docker</p>
    <a href="/">Back to Home</a>
    """

@app.route("/contact")
def contact():
    return """
    <h1>Contact Page</h1>
    <p>Email: yourname@gmail.com</p>
    <a href="/">Back to Home</a>
    """

@app.route("/skills")
def skills():
    return """
    <h1>Skills Page</h1>
    <ul>
        <li>Python 🐍</li>
        <li>Flask 🌐</li>
        <li>Docker 🐳</li>
    </ul>
    <a href="/">Back to Home</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True) 