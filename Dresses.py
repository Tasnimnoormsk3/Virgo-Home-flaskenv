from flask import Flask, render_template
 
app = Flask(__name__)
 
dresses = [
{"name": "Lyrical dress", "color":"Lyrical dress","price":"NZD 120.99","image": "Images/dresses 1.jpg"},
{"name": "Region dress",    "color": "Red stripped","price": "NZD 152.99","image": "Images/dresses 2.jpg"},
{"name": "Checkered dress", "color": "Red","price": "NZD 111.99","image": "Images/dresses 3.jpg"},
{"name": "Embroidered floral",  "color": "Beige","price": "NZD 187.99","image": "Images/dresses 4.jpg"},
{"name": "Midsummer sunflower", "color": "Green","price": "NZD 130.99","image": "Images/dresses 5.jpg"},
{"name": "Summer modest",   "color": "Light Blue","price": "NZD 165.99","image": "Images/dresses 6.jpg"},
{"name": "Leona retro", "color": "Orange","price": "NZD 189.99","image": "Images/dresses 7.jpg"},
{"name": "Calliopsis",  "color": "Yellow","price": "NZD 125.99","image": "Images/dresses 8.jpg"},
{"name": "Academia retro",  "color": "Green","price": "NZD 106.99","image": "Images/dresses 9.jpg"},
{"name": "Emma 33", "color": "Brown","price": "NZD 146.99","image": "Images/dresses 10.jpg"},
{"name": "Yolandus",    "color": "Sea Green","price": "NZD 178.99","image": "Images/dresses 11.jpg"},
{"name": "Jual flowy",  "color": "Olive","price": "NZD 116.99","image": "Images/dresses 12.jpg"},
{"name": "Cottage core",    "color": "Creamy Orange","price": "NZD 110.99","image": "Images/dresses 13.jpg"},
{"name": "Rosa rubus",  "color": "Pink","price": "NZD 136.99","image": "Images/dresses 14.jpg"},
{"name": "Evergarden",  "color": "Maroon","price": "NZD 162.99","image": "Images/dresses 15.jpg"},
{"name": "Pauline plaid",   "color": "Taupe","price": "NZD 145.99","image": "Images/dresses 16.jpg"},
]
 
@app.route('/')
def home():
    return render_template('dresses.html',products=dresses)
 
if __name__ == '__main__':
    app.run(debug=True)
 
 