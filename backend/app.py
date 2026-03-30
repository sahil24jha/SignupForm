from flask import Flask, request, jsonify
from dotenv import load_dotenv
from pymongo.server_api import ServerApi
import os
import pymongo

load_dotenv()
MONGO_URI = os.getenv('MONGO_URI')

# Create a new client and connect to the server
client = pymongo.MongoClient(MONGO_URI, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

#creating a database called test in mongoDB
db = client.test

#creating a collection in test database
collection = db['SignUp_creds']


app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is running!"

@app.route("/submit", methods=['POST'])
def submit():

    form_data = dict(request.json)

    collection.insert_one(form_data)

    return 'Data submitted Successfully!'

@app.route("/api")
def view():
    data = collection.find()

    data = list(data)

    for item in data:
        print(data)
        del item ['_id']

    data = {
        'data': data
    }

    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port = 9000, debug=True)
