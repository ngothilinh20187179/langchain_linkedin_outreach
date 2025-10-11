from flask import Flask, render_template, request, jsonify
from backend.main import linkedin_outreach

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/linkedin-profile", method=["POST"])
def getprofile():
    username = request.form["name"]
    summary, profile_url = linkedin_outreach(username=username)
    return jsonify(
        {
            "summary": summary.todict(),
            "avatar_url": profile_url
        }
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)