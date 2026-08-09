import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

app = Flask(__name__)

app.jinja_env.filters["usd"] = usd

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    rows = db.execute(
        "SELECT symbol, SUM(shares) as total_shares FROM transactions WHERE user_id = ? GROUP BY symbol HAVING total_shares > 0",
        user_id,
    )
    holdings = []
    grand_total = 0
    for row in rows:
        stock = lookup(row["symbol"])
        total_value = stock["price"] * row["total_shares"]
        grand_total += total_value
        holdings.append(
            {
                "symbol": stock["symbol"],
                "name": stock["name"],
                "shares": row["total_shares"],
                "price": stock["price"],
                "total": total_value,
            }
        )
    user_rows = db.execute("SELECT cash FROM users WHERE id = ?", user_id)
    cash = user_rows[0]["cash"]
    grand_total += cash
    return render_template("index.html", holdings=holdings, cash=cash, grand_total=grand_total)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares_str = request.form.get("shares")
        if not symbol:
            return apology("must provide symbol")
        stock = lookup(symbol)
        if not stock:
            return apology("invalid symbol")
        try:
            shares = int(shares_str)
            if shares <= 0:
                return apology("shares must be a positive integer")
        except (ValueError, TypeError):
            return apology("shares must be a positive integer")
        user_id = session["user_id"]
        total_cost = stock["price"] * shares
        user_rows = db.execute("SELECT cash FROM users WHERE id = ?", user_id)
        user_cash = user_rows[0]["cash"]
        if user_cash < total_cost:
            return apology("can't afford")
        db.execute("UPDATE users SET cash = cash - ? WHERE id = ?", total_cost, user_id)
        db.execute(
            "INSERT INTO transactions (user_id, symbol, shares, price) VALUES(?, ?, ?, ?)",
            user_id,
            stock["symbol"],
            shares,
            stock["price"],
        )
        flash("Bought!")
        return redirect("/")
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    user_id = session["user_id"]
    transactions = db.execute(
        "SELECT symbol, shares, price, timestamp FROM transactions WHERE user_id = ? ORDER BY timestamp DESC",
        user_id,
    )
    return render_template("history.html", transactions=transactions)


@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 403)
        elif not request.form.get("password"):
            return apology("must provide password", 403)
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)
        session["user_id"] = rows[0]["id"]
        return redirect("/")
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    if request.method == "POST":
        symbol = request.form.get("symbol")
        if not symbol:
            return apology("must provide symbol")
        stock = lookup(symbol)
        if not stock:
            return apology("invalid symbol")
        return render_template("quoted.html", stock=stock)
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        if not username:
            return apology("must provide username")
        if not password:
            return apology("must provide password")
        if not confirmation:
            return apology("must provide confirmation")
        if password != confirmation:
            return apology("passwords do not match")
        hash_pw = generate_password_hash(password)
        try:
            user_id = db.execute(
                "INSERT INTO users (username, hash) VALUES(?, ?)", username, hash_pw
            )
        except ValueError:
            return apology("username already exists")
        session["user_id"] = user_id
        return redirect("/")
    else:
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    user_id = session["user_id"]
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares_str = request.form.get("shares")
        if not symbol:
            return apology("must select symbol")
        try:
            shares = int(shares_str)
            if shares <= 0:
                return apology("shares must be a positive integer")
        except (ValueError, TypeError):
            return apology("shares must be a positive integer")
        rows = db.execute(
            "SELECT SUM(shares) as total_shares FROM transactions WHERE user_id = ? AND symbol = ?",
            user_id,
            symbol,
        )
        if not rows or rows[0]["total_shares"] is None or rows[0]["total_shares"] < shares:
            return apology("too many shares")
        stock = lookup(symbol)
        if not stock:
            return apology("invalid symbol")
        total_sale = stock["price"] * shares
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?", total_sale, user_id)
        db.execute(
            "INSERT INTO transactions (user_id, symbol, shares, price) VALUES(?, ?, ?, ?)",
            user_id,
            stock["symbol"],
            -shares,
            stock["price"],
        )
        flash("Sold!")
        return redirect("/")
    else:
        symbols = db.execute(
            "SELECT symbol FROM transactions WHERE user_id = ? GROUP BY symbol HAVING SUM(shares) > 0",
            user_id,
        )
        return render_template("sell.html", symbols=symbols)


@app.route("/add_cash", methods=["GET", "POST"])
@login_required
def add_cash():
    if request.method == "POST":
        amount_str = request.form.get("amount")
        try:
            amount = float(amount_str)
            if amount <= 0:
                return apology("amount must be positive")
        except (ValueError, TypeError):
            return apology("invalid amount")
        user_id = session["user_id"]
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?", amount, user_id)
        flash("Cash added!")
        return redirect("/")
    else:
        return render_template("add_cash.html")
