from flask import Flask, request, jsonify
from vault import store_agent, get_agent

app = Flask(__name__)

@app.route("/agent/store", methods=["POST"])
def store():
    data = request.json
    name = data["name"]
    memory = data["memory"]

    store_agent(name, memory)

    return jsonify({"status": "stored"})

@app.route("/agent/<name>", methods=["GET"])
def get(name):
    data = get_agent(name)
    return jsonify({"data": data})

app.run(port=5000)
