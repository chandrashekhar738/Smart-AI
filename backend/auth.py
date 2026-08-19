from flask import Blueprint, request, jsonify
import sqlite3


auth = Blueprint('auth', __name__)
conn = sqlite3.connect('learning.db', check_same_thread=False)
cursor = conn.cursor()


@auth.route('/register', methods=['POST'])
def register():
data = request.json
cursor.execute("INSERT INTO users(username,password,role) VALUES (?,?,?)",
(data['username'], data['password'], 'user'))
conn.commit()
return jsonify({'message': 'Registered successfully'})


@auth.route('/login', methods=['POST'])
def login():
data = request.json
cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
(data['username'], data['password']))
user = cursor.fetchone()
if user:
return jsonify({'message': 'Login success', 'role': user[3]})
return jsonify({'message': 'Invalid credentials'}), 401