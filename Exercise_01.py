# 1. Build a User List API using Flask: 
# a. Create a Flask server with endpoint /users returning a static list of 5 users (JSON).  
# b. Add endpoint /users/<id> to return details of a specific user.
             
from flask import Flask, jsonify 

app = Flask(__name__) 

users = [ 
    {"id":1,"name":"John Doe","email":"john@example.com","city":"New York"}, 
    {"id":2,"name":"Alice Smith","email":"alice@example.com","city":"Los Angeles"}, 
    {"id":3,"name":"Bob Johnson","email":"bob@example.com","city":"Chicago"}, 
    {"id":4,"name":"Emma Brown","email":"emma@example.com","city":"Houston"}, 
    {"id":5,"name":"David Wilson","email":"david@example.com","city":"Miami"} 
]

@app.route('/users', methods=['GET']) 
def get_users():     
    return jsonify(users)


@app.route('/users/<int:user_id>', methods=['GET']) 
def get_user(user_id): 
    for user in users: 
        if user['id']==user_id: 
            return jsonify(user)
        
        return jsonify({'message':'User not found'}),404 


if __name__=='__main__': 
    app.run(debug=True)






