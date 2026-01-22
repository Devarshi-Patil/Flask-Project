app = Flask(_name_)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/github-webhook/", methods=["POST"])
def github_webhook():
    data = request.json
    print("GitHub Webhook Received")
    print(data)
    return "OK", 200

if _name_ == "main":
    app.run(debug=True, port=8080)