from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<h1>Hola mundo</h1>"

@app.route("/acerca")
def acerca():
    return"<h1>Seccion acerca</h1>"