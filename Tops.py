from flask import Flask, render_template

app = Flask(__name__)

tops = [
    {"name": "Floral top",       "color": "Multicolor", "price": "NZD $80.99", "image": "Images/tops 1.jpg"},
    {"name": "Allied top",       "color": "Camel",      "price": "NZD $62.99", "image": "Images/tops 2.jpg"},
    {"name": "Tabard shirt",     "color": "Orange",     "price": "NZD $59.99", "image": "Images/tops 3.jpg"},
    {"name": "Dotted Shirt",     "color": "Chili Red",  "price": "NZD $75.99", "image": "Images/tops 4.jpg"},
    {"name": "Autumn blouse",    "color": "Chili Red",  "price": "NZD $79.99", "image": "Images/tops 5.jpg"},
    {"name": "Polka dot shirt",  "color": "Red",        "price": "NZD $60.99", "image": "Images/tops 6.jpg"},
    {"name": "Wilfred blouse",   "color": "Purple",     "price": "NZD $55.99", "image": "Images/tops 7.jpg"},
    {"name": "Basquet Shirt",    "color": "White",      "price": "NZD $49.99", "image": "Images/tops 8.jpg"},
    {"name": "Pucci print",      "color": "Pink",       "price": "NZD $82.99", "image": "Images/tops 9.jpg"},
    {"name": "Vince floral",     "color": "Red",        "price": "NZD $60.99", "image": "Images/tops 10.jpg"},
    {"name": "Soft floral",      "color": "White",      "price": "NZD $68.99", "image": "Images/tops 11.jpg"},
    {"name": "Chemisier blouse", "color": "Red",        "price": "NZD $58.99", "image": "Images/tops 12.jpg"},
    {"name": "Tosca shirt",      "color": "Black",      "price": "NZD $80.99", "image": "Images/tops 13.jpg"},
    {"name": "Almido shirt",     "color": "White",      "price": "NZD $50.99", "image": "Images/tops 14.jpg"},
    {"name": "Daisy shirt",      "color": "Red",        "price": "NZD $78.99", "image": "Images/tops 15.jpg"},
    {"name": "Ecru palm shirt",  "color": "Green",      "price": "NZD $75.99", "image": "Images/tops 16.jpg"},
]

@app.route('/')
def home():
    return render_template('tops.html', products=tops)

if __name__ == '__main__':
    app.run(debug=True)