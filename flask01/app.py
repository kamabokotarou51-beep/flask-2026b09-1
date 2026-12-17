
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", player="勇者",
                           hp=80, items=["剣", "盾", "薬草","地図"])
@app.route("/battle")
def battle():
    enemies = [
        {"name": "スライム", "hp": 10},
        {"name": "ゴブリン", "hp": 25},
        {"name": "ドラゴン", "hp": 100},
    ]
    return render_template("battle.html", enemies=enemies)

