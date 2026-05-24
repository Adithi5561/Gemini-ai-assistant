from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types  # కొత్తగా ఈ లైన్ యాడ్ చేసాం

app = Flask(__name__)

API_KEY = "AIzaSyB1PXroSjq0i9jzJEkH0IfuHO3jjPmD9pk"
client = genai.Client(api_key=API_KEY)

@app.route('/')
def home():
    return render_template('gemini.html')

@app.route('/ask', methods=['POST'])
def ask_gemini():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'response': 'Please enter a message.'})
        
    try:
        # జెమిని ఇంటర్నెట్‌లో వెతకడానికి గూగుల్ సెర్చ్ టూల్‌ను ఆన్ చేస్తున్నాం
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[{"google_search": {}}]  # This enables real-time Google Search!
            )
        )
        return jsonify({'response': response.text})
    except Exception as e:
        return jsonify({'response': f"Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)