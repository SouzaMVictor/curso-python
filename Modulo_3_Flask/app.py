from flask import Flask

# __name__ = "__main__"
app = Flask(__name__)

# criação de rota para comunicar com o navegador
# receber e devolver informações

# criação da rota básica
@app.route("/")
def hello_world():
    return "Hello, World!"

@app.route("/about")
def about():
    return "Página sobre"
# essa forma é feita para desenvolvimento local
if __name__ == "__main__":
    app.run(debug=True)



# mensagem que aparece no terminal
"""
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 893-878-330
127.0.0.1 - - [29/Dec/2026 18:30:52] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [29/Dec/2026 18:30:52] "GET /favicon.ico HTTP/1.1" 404 -
"""