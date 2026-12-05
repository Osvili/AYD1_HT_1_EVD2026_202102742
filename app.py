from flask import Flask, jsonify

app = Flask(__name__)
app.json.sort_keys = False
app.json.ensure_ascii = False


@app.get("/")
def obtener_info():
    return jsonify(
        {
            "nombre": "Estuardo Osvili Coronado Miranda",
            "album_favorito": "Mago de oz; Celtic Land",
        }
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
