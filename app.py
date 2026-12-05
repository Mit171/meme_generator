import os
from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    image = Image.open(request.files["image"]).convert("RGB")
    top_text = request.form["top_text"]
    bottom_text = request.form["bottom_text"]

    draw = ImageDraw.Draw(image)
    width, height = image.size
    font = ImageFont.load_default(size=max(12, width // 15))

    draw.text((width / 2, 10), top_text,
              font=font, fill="white", anchor="mt",
              stroke_width=2, stroke_fill="black")

    draw.text((width / 2, height - 10), bottom_text,
              font=font, fill="white", anchor="mb",
              stroke_width=2, stroke_fill="black")

    output = BytesIO()
    image.save(output, format="PNG")
    output.seek(0)

    return send_file(output, mimetype="image/png")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
