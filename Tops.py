from flask import Flask, render_template
 
app = Flask(__name__)
 
products = [
    {"name": "Floral top", "color": "multicolor", "price": "NZD $80.99", "image": "image 1.jpg"},
    {"name": "Allied top", "color": "camel", "price": "NZD $62.99", "image": "image 2.jpg"},
    {"name": "Tabard shirt", "color": "orange", "price": "NZD $59.99", "image": "image 3.jpg"},
    {"name": "Dotted Shirt", "color": "chili red", "price": "NZD $75.99", "image": "image 4.jpg"},
    {"name": "Autumn blouse", "color": "chili red", "price": "NZD $79.99", "image": "image 5.jpg"},
    {"name": "Polka dot shirt", "color": "red", "price": "NZD $60.99", "image": "image 6.jpg"},
    {"name": "Wilfred blouse", "color": "purple", "price": "NZD $55.99", "image": "image 7.jpg"},
    {"name": "Basquet Shirt", "color": "white", "price": "NZD $49.99", "image": "image 8.jpg"},
    {"name": "Pucci print", "color": "pink", "price": "NZD $82.99", "image": "image 9.jpg"},
    {"name": "Vince floral", "color": "red", "price": "NZD $60.99", "image": "image 10.jpg"},
    {"name": "Soft floral", "color": "white", "price": "NZD $68.99", "image": "image 11.jpg"},
    {"name": "Chemisier blouse", "color": "red", "price": "NZD $58.99", "image": "image 12.jpg"},
    {"name": "Tosca shirt", "color": "black", "price": "NZD $80.99", "image": "image 13.jpg"},
    {"name": "Almido shirt", "color": "white", "price": "NZD $50.99", "image": "image 14.jpg"},
    {"name": "Daisy shirt", "color": "red", "price": "NZD $78.99", "image": "image 15.jpg"},
    {"name": "Ecru palm shirt", "color": "green", "price": "NZD $75.99", "image": "image 16.jpg"},
]
 
@app.route('/')
def home():
    return render_template('tops.html',products=products)
 
if __name__ == '__main__':
    app.run(debug=True)
 
 