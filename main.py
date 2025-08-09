from flask import Flask, request, jsonify
import json
import os
all_scores = []

app = Flask(__name__)

def save_all_scores():
    with open("database.json","w") as file:
        file.write(json.dumps(all_scores))


@app.route("/submit_score", methods=["POST"])
def handle_submit_score():
    if request.is_json:
        data = request.get_json()

        # Store the score in memory (simple example)
        all_scores.append(data)

        print(f"Received JSON data: {data}")
        save_all_scores()
        return jsonify({
            "message": "JSON data received successfully!",
            "received_data": data
        }), 200

    else:
        return jsonify({"error": "Request must be JSON"}), 400

        

@app.route("/ping", methods=["GET"])
def handle_ping():
    return "Server is Online",200


@app.route("/get_scores", methods=["GET"])
def handle_get_scores():
    sorted_scores = sorted(all_scores, key=lambda x: (-x["score"], x["player_name"]))
    return jsonify(sorted_scores), 200


if __name__ == "__main__":
    if(os.path.isfile("database.json")):
        with open("database.json","r") as file:
            all_scores=json.load(file)
    app.run(debug=True)
