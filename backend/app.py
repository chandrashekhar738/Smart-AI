from flask import Flask, jsonify, request
from flask_cors import CORS
from auth import auth
from ai_engine import generate_learning


app = Flask(__name__)
CORS(app)


app.register_blueprint(auth, url_prefix='/api')


@app.route('/api/learn', methods=['POST'])
def learn():
data = request.json
content = generate_learning(data['topic'], data['level'])
return jsonify({'content': content})


if __name__ == '__main__':
app.run(debug=True)