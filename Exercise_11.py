# 11. Build a Simple Shopping Cart

from flask import Flask, request, jsonify

app = Flask(__name__)

cart = []

# Add product
@app.route('/cart', methods=['POST'])
def add_product():
    data = request.get_json()

    cart.append(data)

    return jsonify({"message": "Product added successfully"}), 201


# View cart
@app.route('/cart', methods=['GET'])
def view_cart():
    total = sum(item['price'] for item in cart)

    return jsonify({
        "items": cart,
        "total": total
    })


# Remove product
@app.route('/cart/<int:id>', methods=['DELETE'])
def remove_product(id):
    for item in cart:
        if item['id'] == id:
            cart.remove(item)
            return jsonify({"message": "Product removed"})

    return jsonify({"message": "Product not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)






# workflow of n8n
# const student = $input.first().json;

# if (!student.name || !student.email) {
#     return [{
#         json: {
#             status: "failure",
#             message: "Name and email are required"
#         }
#     }];
# }

# return [{
#     json: {
#         status: "success",
#         message: "Student registered successfully",
#         data: {
#             name: student.name,
#             email: student.email
#         }
#     }
# }];