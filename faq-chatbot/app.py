from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="AIzaSyDwwuOLNUpTveOoH8uOJmAR2208-Cp7adw")

# Load FAQ from CSV
faq_df = pd.read_csv("faqq.csv")
faq_text = "\n".join([f"Q: {row['Question']}\nA: {row['Answer']}" for _, row in faq_df.iterrows()])

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize Gemini model
model = genai.GenerativeModel("gemini-pro")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    # Gemini prompt injection with FAQ context
    prompt = f"""
You are a helpful customer support chatbot. Answer ONLY using the FAQ provided below:

{faq_text}

User Question: {user_input}
Respond based ONLY on the FAQ. If the answer is not in the FAQ, say: "I'm sorry, I don't have information on that."
"""

    response = model.generate_content(prompt)
    return jsonify({"reply": response.text.strip()})

if __name__ == "__main__":
    app.run(debug=True)
