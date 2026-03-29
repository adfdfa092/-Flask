from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Сервер працює</h1><p>Це головна сторінка</p>"

@app.route("/about")
def about():
    return "<h1>Про мене</h1><p>Я вивчаю Python</p>"

@app.route("/skills")
def skills():
    return "<h1>Навички</h1><p>Python, HTML, CSS, Flask</p>"

@app.route("/contact")
def contact():
    return "<h1>Контакти</h1><p>Email: Khakhuda@gmail.com</p>"

@app.route("/temperature/<int:t>")
def temperature(t):
    if t < 0:
        return "Мороз"
    elif 0 <= t < 20:
        return "Прохолодно"
    elif 20 <= t < 30:
        return "Тепло"
    else:
        return "Спека"

@app.route("/math/<operation>/<int:a>/<int:b>")
def math(operation, a, b):
    if operation == "add":
        return str(a + b)
    elif operation == "sub":
        return str(a - b)
    elif operation == "mul":
        return str(a * b)
    elif operation == "div":
        if b == 0:
            return "Ділити на 0 не можна"
        return str(a / b)
    else:
        return "Невідома операція"

if __name__ == "__main__":
    app.run(debug=True)