from flask import Flask, render_template, request
from .predictor import PhishingModel

app = Flask(__name__)

model = PhishingModel()  


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    url = request.form.get("url", "").strip()

    if not url:
        return render_template(
            "index.html",
            error="Please enter a URL.",
        )

    try:
        result = model.predict(url)
    except Exception as exc:  
        return render_template(
            "index.html",
            error=f"Error while analyzing URL: {exc}",
        )

    label_text = "Phishing" if result["label"] == 1 else "Legitimate"

    return render_template(
        "result.html",
        url=url,
        label=label_text,
        prob_phishing=round(result["probability_phishing"] * 100, 2),
        prob_legit=round(result["probability_legit"] * 100, 2),
    )


if __name__ == "__main__":
    
    app.run(debug=True)
