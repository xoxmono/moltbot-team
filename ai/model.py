from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/healthz')
def health():
    return jsonify(status='ok')

@app.route('/predict', methods=['POST'])
def predict():
    # Dummy inference – in real life load a model and compute SHAP
    data = request.get_json()
    # Return a fixed risk and dummy SHAP explanation
    return jsonify({
        'risk': 0.87,
        'explanation': [
            {'feature': 'lactate', 'impact': 0.32},
            {'feature': 'heart_rate', 'impact': 0.21}
        ]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
