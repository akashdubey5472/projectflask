from flask import Flask, request

app = Flask(__name__)

@app.route("/hello", methods=['GET', 'POST'])
def hello():
    if request.method == "GET":
        return "You made a GET request\n"
    elif request.method == "POST":
        return "You made a POST request\n"
    else:
        return "You will never see this message\n"

if __name__ == "__main__":
    app.run(debug=True)
