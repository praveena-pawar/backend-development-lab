# 2. Create a Student Registration API:  
# a. Build a Flask API with endpoint /register to accept name and email using POST.  
# b. Validate email format and return success or error message.  

from flask import Flask, request, jsonify 
import re 

app = Flask(__name__)

@app.route('/register', methods=['POST']) 
def register():      
    data = request.get_json()  

    name = data.get('name')     
    email = data.get('email') 

    # Check name and email     
    if not name or not email:         
        return jsonify({"message": "Name and email are required"}), 400
          
    # Validate email format     
    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'      
    if not re.match(pattern, email):         
        return jsonify({"message": "Invalid email format"}), 400 
         
    return jsonify({ 
        "message": "Student registered successfully",
        "name": name, 
        "email": email
    }),201

if __name__ == '__main__':
    app.run(debug=True) 












