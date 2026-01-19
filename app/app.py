from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Agro-Digital Platformaga xush kelibsiz!"})

@app.route('/products')
def get_products():
    with open('app/products.json') as f:
        products = json.load(f)
    return jsonify(products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)