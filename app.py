from flask import flask, jsonify
app= Flask(_name_)
#Grocery information
student=[	
	{"id":1,"name":"Rice","price":60},
	{"id":2,"name":"milk","price":30},
	{"id":3,"name":"sugar","price":45},
        {"id":4,"name":"tomatoes","price":40},
        {"id":5,"name":"potatoes","price":35} 

]
cart =[]
order=[]
#Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>welcome to Grocery Store</h2>
    <p>Python FLASK Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/Orders">Place Order</a>
    """
# view products
@app.route("/products")
def View_product():
    return jsonify(products)
# Add rice to cart
@app.route("/cart")
def add_cart():
    cart.append(products[0])
    return jsonify({
           "message":"Rice added to cart",
           "cart": cart
})
#Place order
@app.route("/orders")
def place_order():
      if not cart:
         return jsonify({"message": "cart is empty"})
          total = sum(item["price"] for item in cart)
         order = {
              "order_id": len(orders) + 1,
              "total": total,
              "status": "Order Confirmed"
}
order.append(order)
cart.clear()
return jsonify(order)
#run application
if__name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.grt("PORT",5000))
    )
       
