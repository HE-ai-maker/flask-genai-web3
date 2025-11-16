from flask import Flask, render_template, request
import google.generativeai as genai
import os

# 使用环境变量存储API密钥
genai.configure(api_key=os.getenv("GOOGLE_API_KEY", "your-api-key-here"))

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")

@app.route("/main", methods=["GET", "POST"])
def main():
    r = request.form.get("q", "访客")
    return render_template("main.html", r=r)

@app.route("/genAI", methods=["GET", "POST"])
def genAI():
    q = request.form.get("q")
    
    try:
        # 使用新的Gemini API
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(q)
        answer = response.text
    except Exception as e:
        answer = f"错误: {str(e)}"
    
    return render_template("genAI.html", r=answer)

@app.route("/DDDD", methods=["GET", "POST"])
def dapp():
    # 去中心化应用路由
    return render_template("dapp.html")


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(debug=False, host='0.0.0.0', port=port)