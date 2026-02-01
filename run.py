# https://flask.palletsprojects.com/en/2.3.x/
# https://pythonbasics.org/flask-http-methods/
import os
from flask import Flask, session
from route import route 
def main():
    app = Flask(__name__,template_folder='templates',static_folder='static')
    app.config['MAX_CONTENT_PATH']=1000 
    app.secret_key = "1234"
    route(app)
    app.run('0.0.0.0', 5000, debug=True)
main()