from flask import Flask, render_template, request
import csv

app = Flask(__name__)


def load_rates():
    rates = []
    with open("rates.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile, delimiter=";")
        for row in reader:
            rates.append(row)
    return rates


@app.route("/", methods=["GET", "POST"])
def index():
    rates = load_rates()
    result = None

    if request.method == "POST":
        code = request.form["currency"]
        amount = float(request.form["amount"])

        selected = next(r for r in rates if r["code"] == code)
        ask_price = float(selected["ask"])

        result = round(amount * ask_price, 2)

    return render_template("index.html", rates=rates, result=result)


if __name__ == "__main__":
    app.run(debug=True)