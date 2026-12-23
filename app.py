from flask import Flask, request
app = Flask(__name__)
@app.route('/')
def home():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr); device = request.headers.get('User-Agent'); print(f"New Visitor IP: {ip} Device: {device}", flush=True); return f"<h1>Welcome!</h1><p>Ei site e dhukle apnar IP log hoy.</p><p>Apnar IP: <b>{ip}</b></p>"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
