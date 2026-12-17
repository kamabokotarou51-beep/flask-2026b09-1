from flask import Flask, render_template

app = Flask(__name__)
player = "勇者"

@app.route("/")
def index():
    return render_template("menu.html", player=player)

@app.route("/walk")
def walk():
    return render_template("action.html", player=player,
                           message="森を歩いた。")

@app.route("/battle")
def battle():
    enemies = [
        {"name": "スライム", "hp": 10},
        {"name": "ゴブリン", "hp": 25},
        {"name": "ドラゴン", "hp": 100},
    ]
    return render_template("battle.html", enemies=enemies)

@app.route("/rest")
def rest():
    return render_template("action.html", player=player,
                           message="宿屋で休んだ。")