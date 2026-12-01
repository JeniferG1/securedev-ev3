from flask import Flask, request, make_response
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    # correccion 1: Escapado de entrada con escape() para neutralizar XSS Reflejado
    user_input = escape(request.args.get('input', ''))
    response = make_response(f'<h1>{user_input}</h1>')

    # correccion 2: Cabeceras de seguridad HTTP recomendadas por OWASP ZAP
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=()'
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    return response

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)