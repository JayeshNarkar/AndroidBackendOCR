from flask import Flask
from groq import Groq
import os

api_key = os.getenv("API_KEY")

model="openai/gpt-oss-20b"

client = Groq(
    api_key=api_key,
)

app = Flask(__name__)

@app.route("/chatgpt/<question>", methods=['GET'])
def chatgpt_route(question):    
    response = chatgpt_query(question)
    return {
        "status":"success",
        "input": question,
        "response":response
    }

def chatgpt_query(question):
    chat_completion = client.chat.completions.create(
        messages=[
        {
            "role": "user",
            "content": question,
        }
    ],
    model=model,
    )
    return chat_completion.choices[0].message.content

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)