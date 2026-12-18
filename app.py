import os
from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = []

@app.get("/health")
def health():
    return jsonify(status="ok", env=os.getenv("APP_ENV", "dev"))

@app.get("/tasks")
def list_tasks():
    return jsonify(tasks)

@app.post("/tasks")
def add_task():
    data = request.get_json()
    task = {"id": len(tasks) + 1, "title": data["title"]}
    tasks.append(task)
    return jsonify(task), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
