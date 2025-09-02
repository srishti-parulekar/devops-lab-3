from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, this is Flask running with Git branching model!"

@app.route('/about')
def about():
    return "This is the About page."

@app.route('/hello')
def hello():
    return "Hello from the feature branch!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
