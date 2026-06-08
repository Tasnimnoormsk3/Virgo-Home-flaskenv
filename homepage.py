

from flask import Flask, render_template
from pants import pants
from outerwear import outerwear
from accessories import accessories

app = Flask(__name__)

tops = [
    {"name": "Tabard clothes", "price": "$40.00", "image": "/static/images/tops1.jpg"},
    {"name": "Floral top", "price": "$45.00", "image": "/static/images/tops2.jpg"},
    {"name": "Printed floral top", "price": "$55.00", "image": "/static/images/tops3.jpg"},
    {"name": "Mushroom shirt", "price": "$35.00", "image": "/static/images/tops4.jpg"}
]

dresses = [
    {"name": "Patchwork blue", "price": "$65.00", "image": "/static/images/dress1.jpg"},
    {"name": "Checkered dress", "price": "$70.00", "image": "/static/images/dress2.jpg"},
    {"name": "Red stripped", "price": "$80.00", "image": "/static/images/dress3.jpg"},
    {"name": "Ivory dress", "price": "$75.00", "image": "/static/images/dress4.jpg"}
]


@app.route('/')
def home():
    return render_template(
        "home.html",
        tops=tops,
        pants=pants[:4],
        dresses=dresses,
        outerwear=outerwear[:4],
        accessories=accessories[:4]
    )


@app.route('/pants')
def pants_page():
    return render_template(
        "pants.html",
        pants=pants
    )


@app.route('/outerwear')
def outerwear_page():
    return render_template(
        "outerwear.html",
        outerwear=outerwear
    )


@app.route('/accessories')
def accessories_page():
    return render_template(
        "accessories.html",
        accessories=accessories
    )


if __name__ == "__main__":
    app.run(debug=True)