# // 8.Build a Login API:  
# // a. Create API /login that checks username and password (hardcoded).  
# // b. Return success or failure response in JSON.  

from flask import Flask, request, jsonify

app = Flask(__name__)

# Hardcoded credentials
correct_username = "admin"
correct_password = "12345"

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    username = data.get('username')
    password = data.get('password')

    if username == correct_username and password == correct_password:
        return jsonify({
            "status": "success",
            "message": "Login successful"
        }), 200

    else:
        return jsonify({
            "status": "failure",
            "message": "Invalid username or password"
            
        }), 401


if __name__ == '__main__':
    app.run(debug=True)