from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html', nome="Amigos")

@app.oute('/nome')
def nome(): 
    nome= [
         {"nome": "Ana", "email": "ana@email.com"}
    ]