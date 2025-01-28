from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    # some HTML code
    return "<h1>Hello, World!</h1>"

@app.route("/xyz")
def xyz():
    return "<h1>XYZ</h1>"

@app.route("/greet/<name>")
def greet(name):
    return f"Hello, {name}!"

@app.route("/add/<int:num1>+<int:num2>")
def add(num1, num2):
    return f"Sum is {num1 + num2}"

@app.route("/sub/<int:num1>-<int:num2>")
def sub(num1, num2):
    return f"Sub is {num1 - num2}"

@app.route("/mul/<int:num1>*<int:num2>")
def mul(num1, num2):
    return f"Mul is {num1 * num2}"

@app.route("/div/<int:num1>/<int:num2>")
def div(num1, num2):
    return f"Div is {num1 / num2}"

@app.route("/path/<path:subpath>")
def show_subpath(subpath):
    return f'Subpath {subpath}'

@app.route("/post/<int:post_id>")
def show_post(post_id):
    return f'Post {post_id}'

@app.route("/user/<username>")
def show_user_profile(username):
    return f'User {username}'

@app.route("/userid/<int:userid>")
def show_user_profile_by_id(userid):
    return f'User {userid}'

@app.route("/hello", methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello():
    if request.method == "GET":
        return "You made a GET request\n"
    elif request.method == "POST":
        return "You made a POST request\n"
    elif request.method == "PUT":
        return "You made a PUT request\n"
    elif request.method == "DELETE":
        return "You made a DELETE request\n"
    else:
        return "You will never see this message\n"
    
@app.route("/json", methods=['POST'])
def handle_json():
    data = request.get_json()
    if data:
        print(data)
        return jsonify(data), 200
    else:
        return "Invalid JSON", 400

if __name__ == "__main__":
    app.run(debug=True)
