from flask import flask
app=Flask(__name__)
@app.route('/')
def home():
    return "ola mundo"
@app.route("/soma")
def soma():
    resultado=2+2
    return f"O resultado da soma é {resultado}"
if __name__=="__main__":
    app.run(debug=True)
    
    
