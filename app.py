from flask import Flask

app = Flask(_name_)

@app.route('/')
def home():
    return """
    <h1>Welcome to Docker Practical Exam!</h1>
    <h2>My First Docker Application</h2>
    <p>Application is running successfully.</p>
    <p>Subject: Experiential Learning II</p>
    """

if _name_ == '_main_':
    app.run(host='0.0.0.0', port=8080)