# 14. Deploy Backend API:  
# a. Deploy your API on Render/Vercel/PythonAnywhere.  
# b. Test all endpoints after deployment.

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "API is running successfully"})

if __name__ == '__main__':
    app.run(debug=True)