

from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

from tops import tops
from pants import pants
from dresses import dresses
from outerwear import outerwear
from accessories import accessories

app = Flask(__name__)
app.secret_key = "virgo_secret_key"


@app.context_processor
def inject_cart_count():
    return {
        "cart_count": len(session.get("cart", []))
    }


def create_users_table():
    conn = sqlite3.connect("virgo.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            telephone TEXT,
            address TEXT
        )
    """)

    conn.commit()
    conn.close()


create_users_table()


def get_search_results(search):
    all_products = tops + pants + dresses + outerwear + accessories
    search_results = []

    if search:
        for item in all_products:
            item_name = item.get("name", "").lower()
            item_color = item.get("color", "").lower()

            if search.lower() in item_name or search.lower() in item_color:
                search_results.append(item)

    return search_results


def get_all_products():
    return tops + pants + dresses + outerwear + accessories


def get_product_by_name(product_name):
    all_products = get_all_products()

    for item in all_products:
        if item["name"].lower() == product_name.lower():
            return item

    return None


@app.route("/")
def home():
    return render_template(
        "home.html",
        tops=tops,
        pants=pants,
        dresses=dresses,
        outerwear=outerwear,
        accessories=accessories,
        user_name=session.get("user_name"),
        search="",
        search_results=[]
    )


@app.route("/search")
def search_page():
    search = request.args.get("search", "")
    search_results = get_search_results(search)

    return render_template(
        "home.html",
        tops=tops[:4],
        pants=pants[:4],
        dresses=dresses[:4],
        outerwear=outerwear[:4],
        accessories=accessories[:4],
        user_name=session.get("user_name"),
        search=search,
        search_results=search_results
    )


@app.route("/product/<product_name>")
def product_detail(product_name):
    product = get_product_by_name(product_name)

    if product is None:
        return "Product not found"

    return render_template(
        "product_detail.html",
        product=product,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    product_name = request.form["name"]
    product = get_product_by_name(product_name)

    if product:
        if "cart" not in session:
            session["cart"] = []

        cart = session["cart"]
        cart.append(product)
        session["cart"] = cart

    return redirect(request.referrer or url_for("home"))


@app.route("/cart")
def cart_page():
    cart = session.get("cart", [])

    return render_template(
        "cart.html",
        cart=cart,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/remove_from_cart", methods=["POST"])
def remove_from_cart():
    product_name = request.form["name"]
    cart = session.get("cart", [])

    for item in cart:
        if item["name"] == product_name:
            cart.remove(item)
            break

    session["cart"] = cart

    return redirect(url_for("cart_page"))


@app.route("/clear_cart")
def clear_cart():
    session["cart"] = []
    return redirect(url_for("cart_page"))


@app.route("/tops")
def tops_page():
    return render_template(
        "tops.html",
        tops=tops,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/pants")
def pants_page():
    return render_template(
        "pants.html",
        pants=pants,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/dresses")
def dresses_page():
    return render_template(
        "dresses.html",
        dresses=dresses,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/outerwear")
def outerwear_page():
    return render_template(
        "outerwear.html",
        outerwear=outerwear,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/accessories")
def accessories_page():
    return render_template(
        "accessories.html",
        accessories=accessories,
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/about")
def about_page():
    return render_template(
        "about.html",
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("virgo.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ? AND password = ?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user_name"] = user[1]
            return redirect(url_for("home"))
        else:
            return "Invalid email or password"

    return render_template(
        "login.html",
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/signup", methods=["GET", "POST"])
def signup_page():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        telephone = request.form["telephone"]
        address = request.form["address"]

        conn = sqlite3.connect("virgo.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email, password, telephone, address) VALUES (?, ?, ?, ?, ?)",
            (name, email, password, telephone, address)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("login_page"))

    return render_template(
        "signup.html",
        user_name=session.get("user_name"),
        search=""
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)