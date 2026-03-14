from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/greet', methods=['POST'])
def greet():
    name = request.form['name']
    return redirect(url_for('hello', username=name))

@app.route('/hello')
def hello():
    username = request.args.get('username')
    return render_template('hello.html', name=username)

if __name__ == '__main__':
    app.run(debug=True)