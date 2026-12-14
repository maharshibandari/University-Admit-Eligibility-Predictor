import math
from pathlib import Path
import pickle

from flask import Flask, request, render_template

app = Flask(__name__, template_folder=str(Path(__file__).resolve().parent))
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
# Only load the trusted model bundled with this repository.
with Path(__file__).with_name("university.pkl").open("rb") as model_file:
    model = pickle.load(model_file)

FEATURES = ("gre", "toefl", "rating", "sop", "lor", "cgpa", "research")
MINIMUMS = (290.0, 92.0, 1.0, 1.0, 1.0, 6.8, 0.0)
MAXIMUMS = (340.0, 120.0, 5.0, 5.0, 5.0, 9.92, 1.0)


def parse_features(form):
    if set(form.keys()) != set(FEATURES) or any(
        len(form.getlist(name)) != 1 for name in FEATURES
    ):
        raise ValueError("Provide each of the seven features exactly once.")
    values = [float(form[name]) for name in FEATURES]
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Features must be finite numbers.")
    if values[6] not in (0, 1) or values[2] not in (1, 2, 3, 4, 5):
        raise ValueError("Invalid research or university rating.")
    return [(value - low) / (high - low)
            for value, low, high in zip(values, MINIMUMS, MAXIMUMS)]


@app.route("/")
def home():
    return render_template("Demo2.html")


@app.route("/y_predict", methods=["POST"])
def y_predict():
    try:
        features = parse_features(request.form)
    except (ValueError, OverflowError):
        return "Invalid prediction inputs.", 400
    prediction = float(model.predict([features])[0])
    if not math.isfinite(prediction):
        return "Prediction unavailable.", 500
    if prediction <= 0.5:
        return render_template("noChance.html", prediction_text="Model estimate is at or below the demonstration cutoff.")
    return render_template("chance.html", prediction_text="Model estimate is above the demonstration cutoff.")


if __name__ == "__main__":
    app.run(debug=False)
