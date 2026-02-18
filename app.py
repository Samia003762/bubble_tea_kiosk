from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "bubbletea_secret"

#Menu
tea_menu = {
    "Black Tea": 3.00,
    "Green Tea": 3.00,
    "Jasmine Tea": 3.20,
    "Taro Milk Tea": 3.80
}

boba_menu = {
    "Tapioca Pearls": 0.80,
    "White Pearls": 0.90,
    "Fruit Boba": 1.00
}

milk_options = ["No Milk", "Dairy Milk", "Oat Milk", "Soy Milk"]
sweetness_levels = ["0%", "25%", "50%", "75%", "100%"]
ice_levels = ["No Ice", "Less Ice", "Normal Ice", "Extra Ice"]

@app.route("/")
def index():
    session.clear()
    return render_template("index.html")

@app.route("/tea", methods=["GET","POST"])
def tea():
    if request.method == "POST":
        session["tea"] = request.form["tea"]
        return redirect("/customisation")
    return render_template("tea.html", teas=tea_menu)

@app.route("/customisation", methods=["GET","POST"])
def customisation():
    if request.method == "POST":
        session["milk"] = request.form["milk"]
        session["sweetness"] = request.form["sweetness"]
        session["ice"] = request.form["ice"]
        return redirect("/boba")

    return render_template("customisation.html",
                           milk=milk_options,
                           sweetness=sweetness_levels,
                           ice=ice_levels)

@app.route("/boba", methods=["GET","POST"])
def boba():
    if request.method == "POST":
        session["boba"] = request.form["boba"]
        return redirect("/summary")

    return render_template("boba.html", bobas=boba_menu)

@app.route("/summary")
def summary():
    tea = session.get("tea")
    boba = session.get("boba")

    total = tea_menu[tea] + boba_menu[boba]

    return render_template("summary.html", order=session, total=total)

if __name__ == "__main__":
    app.run(debug=True)