from flask import Flask
import aiml
import os

kernel = aiml.Kernel()
kernel.learn("simple.aiml")

app = Flask(__name__)

@app.route('/<query>')
def index(query):
    return kernel.respond(query)

if __name__ == '__main__':
    app.run(debug=True)