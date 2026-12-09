import os
from cerebras.cloud.sdk import Cerebras
from flask import Flask, render_template, jsonify, request

#A function for chatting with the AI model
def Chat(meassage):

    #Setting the API key
    try:
        client = Cerebras(
        api_key=os.environ.get("CEREBRAS_API_KEY"),
        )

        #Generating the response
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": meassage,
                }
        ],
            model="qwen-3.8-27b",
        )

        # returning only the response
        return response.choices[0].message.content
    except Exception as error:
        raise RuntimeError("Unable to generate AI response")

# Flask application
app = Flask(__name__)


# Home page route
@app.route('/')
def home():
    return render_template("index.html")


# Chat response route
@app.route('/ask', methods=['POST'])
def ask():
    try:
        # Get the message from the frontend
        message = request.form.get('message', '').strip()

        if not message:
            return jsonify({"error": "Message cannot be empty"}), 400

        # Get AI response
        response = Chat(message)

        return jsonify({"response": response})
        

    except Exception as e:
        return jsonify({"error": str(e)}), 500
        print(e)


# Run the application
if __name__ == '__main__':
    app.run(debug=True)

