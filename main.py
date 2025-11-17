from flask import Flask
from flask import render_template
import aiml
import os

kernel = aiml.Kernel()
kernel.learn("simple.aiml")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')
    
@app.route('/<query>')
def chat(query):
    return kernel.respond(query)

if __name__ == '__main__':
    app.run(debug=True)