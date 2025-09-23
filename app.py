from flask import Flask, request, jsonify
from flask_cors import CORS
from langchain_groq import ChatGroq
import os

app = Flask(__name__)
CORS(app)  # Allow frontend requests
app.secret_key = 'super_secret_rotten_shoe_key_123'

# Set your Groq API Key securely (make sure it's exported in environment)
os.environ["GROQ_API_KEY"]

# Initialize LLM model
llm = ChatGroq(model_name='llama-3.3-70b-versatile')

# Internship matching system prompt
matching_prompt = """
You are an internship matching engine.
Compare the student's profile and internship requirements.
Score the student's suitability from 0 to 100.
Return ONLY a JSON object with keys: "score", "reasoning".

Student Profile:
{name}

Internship Requirements:
{requirements}

Output must strictly be:
{{
  "score": <int>,
  "reasoning": "<string>"
}}
"""


@app.route('/match', methods=['POST'])
def match():
    data = request.get_json()
    student_profile = data.get('student_profile', '')
    internship_requirements = data.get('internship_requirements', '')

    # Build the matching prompt
    prompt = matching_prompt.format(
        name=student_profile,
        requirements=internship_requirements
    )
    
    # Call the LLM
    response = llm.predict(prompt).strip()

    try:
        # Try parsing model output as JSON
        import json
        result = json.loads(response)
    except Exception:
        # If parsing fails, wrap response in a fallback JSON
        result = {
            "score": 0,
            "reasoning": "Model did not return valid JSON. Raw response: " + response
        }

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)
