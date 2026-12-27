# flask --app server --debug run --host=0.0.0.0
from flask import Flask, render_template
app = Flask(__name__)

nav = [
    {"title":"Природа Японии", "URL":"/"},
    {"title":"Рельеф", "URL":"/templates/relief.html"},
    {"title":"Растения", "URL":"/templates/vegetation.html"},
    {"title":"Животные", "URL":"/templates/animals.html"},
    {"title":"Глоссарий", "URL":"/templates/glossary.html"},
    {"title":"Об авторе", "URL":"/templates/about.html"},
]
@app.context_processor
def global_context():
    return {
        "nav":nav
    }

@app.route("/")
def main_view():
    return render_template("main.html", name="Природа Японии")

@app.route("/templates/relief.html")
def relief_view():
    return render_template("relief.html", name="Природа Японии - Рельеф")

@app.route("/templates/vegetation.html")
def vegetation_view():
    return render_template("vegetation.html", name="Природа Японии - Растения")

@app.route("/templates/animals.html")
def animals_view():
    return render_template("animals.html", name="Природа Японии - Животные")

@app.route("/templates/glossary.html")
def glossary_view():
    return render_template("glossary.html", name="Природа Японии - Глоссарий")

@app.route("/templates/about.html")
def about_view():
    return render_template("about.html", name="Природа Японии - Об авторе")

if __name__ == "__main__":
    app.run()