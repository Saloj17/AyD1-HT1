from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/favorito', methods=['GET'])
def favorito():
    return jsonify({
        "nombre": "Jose Luis Saloj",
        "album_favorito": "Senderos de traicion",
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)