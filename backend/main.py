from flask import Flask, jsonify, request
import pyrebase

firebase_config = {
    "apiKey": "...",
    "authDomain": "...",
    "databaseURL": "...",
    "projectId": "...",
    "storageBucket": "...",
    "messagingSenderId": "...",
    "appId": "..."
}
firebase = pyrebase.initialize_app(firebase_config)
db = firebase.database()

app = Flask(__name__)

@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({"msg": "Backend up & running"})

@app.route('/api/data', methods=['POST'])
def add_data():
    data = request.json
    db.child("mydata").push(data)
    return jsonify({"msg": "Data added"})

if __name__ == '__main__':
    app.run(debug=True)
