from flask import Flask, request, Response
import requests

app = Flask(__name__)

@app.route("/proxy")
def proxy():
    url = request.args.get("url")
    if not url:
        return "Tambahkan parameter ?url=http://example.com"

    try:
        resp = requests.get(url, timeout=10)
        excluded_headers = ["content-encoding", "content-length", "transfer-encoding", "connection"]
        headers = [(name, value) for (name, value) in resp.headers.items() if name.lower() not in excluded_headers]
        return Response(resp.content, resp.status_code, headers)
    except Exception as e:
        return f"Error: {str(e)}", 500

@app.route("/")
def home():
    return "✅ Proxy server jalan. Gunakan /proxy?url=http://example.com"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
