from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    # КЛЮЧЕВОЕ: слушаем на всех интерфейсах, порт 8080
    app.run(host="0.0.0.0", port=8080)