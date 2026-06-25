

# VIRGO

## Project Description

VIRGO is a vintage clothing e-commerce website built using Flask.

## This project includes:

Product browsing
Product categories
Product detail pages
User signup
User login
Search functionality
Shopping cart
About Us page

## Technologies Used

Python
Flask
HTML
CSS
SQLite
Font Awesome
VS Code

## Main Features

Home page with product sections
Tops category page
Pants category page
Dresses category page
Outerwear category page
Accessories category page
Product detail page
Search bar
Signup page
Login page
Shopping cart page
Remove item from cart
Clear cart option
About Us page
Contact section

## How To Run The Project

1) Open the project folder in VS Code.

2) Open the terminal.

3) Install Flask: pip install flask

4) Run the project: python homepage.py

5) Open this link in the browser: http://127.0.0.1:5000

## Project Structure

VIRGO_FINAL_CLEAN

README.md
homepage.py
tops.py
pants.py
dresses.py
outerwear.py
accessories.py
virgo.db
templates
static

## File Description

homepage.py
Main Flask file. It contains the routes and application logic.
tops.py
Contains product data for tops.
pants.py
Contains product data for pants.
dresses.py
Contains product data for dresses.
outerwear.py
Contains product data for outerwear.
accessories.py
Contains product data for accessories.
templates
Contains all HTML pages.
static/style.css
Contains the CSS styling for the website.
static/images
Contains product and website images.
virgo.db
SQLite database file for user details.

## Database
The project uses SQLite.
User signup and login details are stored in virgo.db.
The users table is created automatically when the application runs.

## Shopping Cart
The cart uses Flask sessions.
Users can add products to the cart.
Users can remove products from the cart.
Users can clear the cart.

 
 