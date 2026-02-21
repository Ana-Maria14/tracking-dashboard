from flask import Flask, jsonify
from flask_cors import CORS

# Inițializăm aplicația
app = Flask(__name__)

# Permitem frontend-ului să comunice cu noi
CORS(app)

# Creăm prima noastră rută (endpoint)
@app.route('/api/test', methods=['GET'])
def test_connection():
    # Returnăm un răspuns formatat JSON (limbajul pe care îl înțelege React-ul)
    return jsonify({
        "status": "success",
        "message": "Salutari din Backend-ul de Python!"
    })

# Pornim serverul doar dacă rulăm acest fișier direct
if __name__ == '__main__':
    app.run(debug=True, port=5000)