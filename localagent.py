from flask import Flask, render_template, request, jsonify
import ollama

app = Flask(__name__)

# Memory list to maintain chat history
memory = []

@app.route("/")
def home():
    return render_template("Localagent.html")

@app.route("/chat", methods=["POST"])
def chat():
    global memory
    user_message = request.json.get("msg")
    
    # 1. Add user message to chat memory
    memory.append({"role": "user", "content": user_message})
    
    try:
        # 2. Get response from local Phi-3 model
        response = ollama.chat(model="phi3", messages=memory)
        agent_reply = response["message"]["content"]
        
        # 3. Add AI response to chat memory
        memory.append({"role": "assistant", "content": agent_reply})
        
        return jsonify({"reply": agent_reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}. Please ensure Ollama is running with 'ollama run phi3' in the background."})

if __name__ == "__main__":
    app.run(debug=True, port=5000)