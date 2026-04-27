from flask import Flask, render_template, request
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


# Home Route
@app.route('/')
def home():
    return render_template('index.html')


# Add Feedback Route (GET + POST)
@app.route('/add', methods=['GET', 'POST'])
def add_feedback():

    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')

        # You can print for debugging
        print(name, message)

        return "Feedback submitted"

    return render_template('add_feedback.html')


if __name__ == '__main__':
    app.run(debug=True)