from flask import Flask, render_template, request
from groq import Groq
import os
#from dotenv import load_dotenv
#from pathlib import Path
#env_path = Path(__file__).resolve().parent / ".env"
#load_dotenv(dotenv_path=env_path)




app = Flask(__name__)

app.config["GROQ_KEY"] = os.getenv("GROQ_KEY")
client = Groq(api_key=app.config["GROQ_KEY"])

@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get data from the HTML form using the input's 'name' attribute
        prompt = request.form.get('input_prompt')
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        result = response.choices[0].message.content
        
        # Process data here, then load a new HTML page with the data
        return render_template("result.html", result=result)
    
    # Load the initial form page on a GET request
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)