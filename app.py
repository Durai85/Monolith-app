from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("<h1>Home</h1>")

@app.route("/users")
def users(): 
    return render_template_string("<h1>Users</h1>")

@app.route("/products")
def products():
    return render_template_string("<h1>Products</h1>")

@app.route("/orders")
def orders():
    return render_template_string("<h1>Orders</h1>")

if __name__ == "__main__": 
    app.run(host='0.0.0.0',port=5000)