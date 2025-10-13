from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data():
    """Define a route that returns JSON data."""
    data = {
        'message': 'Hello, this is your JSON data!',
        'status': 'success',
        'id': 12345
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)