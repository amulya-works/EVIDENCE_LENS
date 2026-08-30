from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    claim = request.form.get("claim", "").strip()
    image = request.files.get("image")

    if not claim:
        return jsonify({
            "success": False,
            "message": "Please enter a claim."
        }), 400

    image_name = image.filename if image else None

    claim_lower = claim.lower()

    if any(word in claim_lower for word in [
        "flood", "flooding", "rain", "cyclone", "storm"
    ]):
        verdict = "SUPPORTED"
        confidence = 91
        explanation = (
            "The claim is related to a flooding or weather event. "
            "The prototype evidence supports the event and location."
        )

    elif any(word in claim_lower for word in [
        "fire", "accident", "crash", "earthquake"
    ]):
        verdict = "MIXED"
        confidence = 72
        explanation = (
            "The claim describes a real-world event, but the "
            "available prototype evidence is not sufficient for "
            "a fully supported verdict."
        )

    elif any(word in claim_lower for word in [
        "celebrity", "actor", "actress", "politician"
    ]):
        verdict = "UNVERIFIED"
        confidence = 54
        explanation = (
            "The claim refers to a person or public event, but "
            "the prototype does not have enough evidence to verify it."
        )

    else:
        verdict = "UNVERIFIED"
        confidence = 45
        explanation = (
            "The prototype could not find enough matching evidence "
            "for this claim."
        )

    result = {
        "success": True,
        "verdict": verdict,
        "confidence": confidence,
        "claim": claim,
        "image": image_name,
        "explanation": explanation
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
