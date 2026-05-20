

from flask import Flask, render_template
from pants import pants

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

outerwear = [
    {"name": "Pea coat", "price": "$90.00", "image": "/static/images/outerwear1.jpg"},
    {"name": "Chesterfield", "price": "$95.00", "image": "/static/images/outerwear2.jpg"},
    {"name": "Ulster coat", "price": "$85.00", "image": "/static/images/outerwear3.jpg"},
    {"name": "Medieval retro", "price": "$100.00", "image": "/static/images/outerwear4.jpg"}
]

accessories = [
    {"name": "Corset belt", "price": "$20.00", "image": "/static/images/accessories1.jpg"},
    {"name": "Hellorso shawl", "price": "$15.00", "image": "/static/images/accessories2.jpg"},
    {"name": "Victorian poke hat", "price": "$10.00", "image": "/static/images/accessories3.jpg"},
    {"name": "Somatchi socks", "price": "$30.00", "image": "/static/images/accessories4.jpg"}
]


@app.route('/')
def home():
    return render_template(
        "home.html",
        tops=tops,
        pants=pants[:4],
        dresses=dresses,
        outerwear=outerwear,
        accessories=accessories
    )


@app.route('/pants')
def pants_page():
    return render_template(
        "pants.html",
        pants=pants
    )


if __name__ == "__main__":
    app.run(debug=True)