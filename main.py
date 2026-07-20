from flask import Flask,render_template,request,jsonify
import json, os
from pridiction import predict_emotion


app = Flask(__name__)
emotions_code={
    "anger": "./static/assets/emojis/Anger.png",
    "fear": "./static/assets/emojis/Empty.png",
    "sadness": "./static/assets/emojis/Sadness.png",
    "love": "./static/assets/emojis/Love.png",
    "surprise": "./static/assets/emojis/Enthusiastic.png",
    "joy": "./static/assets/emojis/Happiness.png"
}

@app.route('/')
def home():
    return render_template("index.html", name ="Jaitanya")

# @app.route("/user/<name>", methods=['GET'])
# def user(name):
#     return f"Hello {name}!"
    
# API HTTP request
# get request : frontend to the backend to get some data to display
# post request: frontend sends some data to backend to store or process 
# put request: frontend sends data to either check/update existing data in backend

FILE="data.json"

def save_entries(data):
    with open(FILE,"w") as f:
        json.dump(data, f)

@app.route("/add", methods=['POST'])
def add_entry():
    data = request.json
    entry_text = data["entry"]
    emotion = predict_emotion(entry_text)
    
    entries = load_entries()
    print(f"{entries}")
    if data["entry"].strip():
        entries.append({
            "text": entry_text,
            "emotion": emotion,
            "emoji": emotions_code[emotion],
        })
        save_entries(entries)
    return jsonify({"status":"Success"})

def load_entries ():
    print("finle Name Is:", FILE)
    if not os.path.exists(FILE):
        return []
    with open(FILE,"r") as f:
        try:
            data = json.load(FILE)
        except json.JSONDecodeError:
            print("File contains invalid JSON syntax.")
            return data

@app.route("/get_entries", methods=['GET'])
def get_entries():
    return jsonify(load_entries())

@app.route ('/delete/<int:index>', methods=['DELETE'])
def delete_entries(index):
    entries = load_entries()
    if 0 <= index < len(entries):
        entries.pop(index)
        save_entries(entries)
        return jsonify({"status": "deleted"})


if __name__ == "__main__":
    app.run(debug=True)
