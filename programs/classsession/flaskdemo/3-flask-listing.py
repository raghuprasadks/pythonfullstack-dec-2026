from flask import Flask
app = Flask(__name__)
products=[
    {'id': 1, 'name': 'Product 1', 'price': 10.99},
    {'id': 2, 'name': 'Product 2', 'price': 19.99},]
@app.route('/')
def welcome():
    return 'product listing'
@app.route('/products')
def list_products():
    product_list = ''
    for product in products:
        product_list += f"ID: {product['id']}, Name: {product['name']}, Price: ${product['price']}<br>"
    return product_list
if __name__ == '__main__':
    app.run(debug=True)