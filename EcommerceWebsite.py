from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'ecommerce_secret_key'

# Sample product list
products = [
    {'id': 1, 'name': 'Laptop', 'price': 55000},
    {'id': 2, 'name': 'Smartphone', 'price': 20000},
    {'id': 3, 'name': 'Headphones', 'price': 1500},
]

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product(product_id):
    item = next((p for p in products if p['id'] == product_id), None)
    return render_template('product.html', product=item)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    cart = session.get('cart', [])
    cart.append(product_id)
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/cart')
def cart():
    cart_ids = session.get('cart', [])
    cart_items = [next(p for p in products if p['id'] == pid) for pid in cart_ids]
    total = sum(item['price'] for item in cart_items)
    return render_template('cart.html', items=cart_items, total=total)

@app.route('/checkout')
def checkout():
    session.pop('cart', None)
    return "<h1>Checkout Successful!</h1><p>Thank you for your purchase.</p>"

if __name__ == '__main__':
    app.run(debug=True)
