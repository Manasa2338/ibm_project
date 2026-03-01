from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 🔴 PUT YOUR OPENROUTER API KEY HERE
API_KEY = "YOUR_OPENROUTER_API_KEY"

def analyze_code(code):
    prompt = f"""
You are a professional senior software engineer.

Analyze the following code:

1. Explain what the code does.
2. Identify logical or syntax errors.
3. Suggest optimizations.
4. Suggest security improvements.
5. Rate code quality out of 10.

Code:
{code}
"""

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        print("FULL API RESPONSE:", result)

        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        elif "error" in result:
            return f"API Error: {result['error']}"
        else:
            return f"Unexpected response: {result}"

    except Exception as e:
        return f"Exception occurred: {str(e)}"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        code = request.form["code"]
        result = analyze_code(code)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)