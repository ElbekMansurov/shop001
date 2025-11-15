from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"id": 1, "name": "Telefon", "price": 1200, "desc": "Yaxshi sifatli smartfon", "img": "https://via.placeholder.com/200"},
    {"id": 2, "name": "Noutbuk", "price": 4500, "desc": "Kuchli noutbuk", "img": "https://via.placeholder.com/200"},
    {"id": 3, "name": "Quloqchin", "price": 150, "desc": "Bluetooth quloqchin", "img": "https://via.placeholder.com/200"}
]

@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/product/<int:pid>")
def product_page(pid):
    product = next((p for p in products if p["id"] == pid), None)
    return render_template("product.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)
