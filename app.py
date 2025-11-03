from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Загружаем данные (имитация "базы КНБ")
with open("data.json", "r", encoding="utf-8") as f:
    DATA = json.load(f)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    message = "Введите данные, чтобы начать поиск 🔍"

    if request.method == "POST":
        name = request.form.get("name", "").strip().lower()
        city = request.form.get("city", "").strip().lower()
        age = request.form.get("age", "").strip()

        # Поиск по фильтрам
        for person in DATA:
            if (
                (not name or name in person["name"].lower()) and
                (not city or city in person["city"].lower()) and
                (not age or str(person["age"]) == age)
            ):
                results.append(person)

        if results:
            message = f"Найдено {len(results)} результат(ов)"
        else:
            message = "Ничего не найдено 😔"

    return render_template("index.html", data=DATA, results=results, message=message)

if __name__ == "__main__":
    app.run(debug=True)
