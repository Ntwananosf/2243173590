from flask import Flask, render_template, redirect, request, url_for
import os
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

app = Flask(__name__)


db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Root'
)
cur = db.cursor()


cur.execute("CREATE DATABASE IF NOT EXISTS Apple")
cur.execute("USE Apple")
cur.execute("""
CREATE TABLE IF NOT EXISTS Apple (
    Name VARCHAR(50),
    Lastname VARCHAR(50),
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    Password VARCHAR(50),
    Email VARCHAR(50)
)
""")
db.commit()


@app.route('/')
def home():
    return render_template("home.html")


@app.route('/signup', methods=['POST', 'GET'])
def signup():
    if request.method == "POST":
        Name = request.form['Name']
        Lastname = request.form['Lastname']
        Password = request.form['Password']
        Email = request.form['email']

        cur.execute(
            "INSERT INTO Apple (Name, Lastname, Password, Email) VALUES (%s, %s, %s, %s)",
            (Name, Lastname, Password, Email)
        )
        db.commit()
    return render_template("signup.html")


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == "POST":
        Password = request.form['Password']
        Email = request.form['email']

        cur.execute("SELECT * FROM Apple WHERE Password=%s AND Email=%s", (Password, Email))
        user = cur.fetchone()
        if user:
            return redirect(url_for('home'))
    return render_template("login.html")


@app.route('/graph')
def display_graph():
    # Load data
    data = pd.read_csv("Apple_data.csv")
    data.drop_duplicates(inplace=True)

    
    plt.figure(figsize=(8, 6))
    plt.title("Electricity usage")
    plt.xlabel("purchase")
    plt.ylabel("product")
    plt.bar(data['purchase'], data['product'])
    plt.tight_layout()

    # Save plot to static folder
    graph_path = os.path.join("static", "graph.png")
    plt.savefig(graph_path)
    plt.close()

    return render_template("graph.html", graph_url=graph_path)


if __name__ == '__main__':
    app.run(debug=True)
