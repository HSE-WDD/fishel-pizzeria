from flask import Flask, render_template, request
from menuitems import menu as menu_items

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/menu')
def menu():
    return render_template("menu.html", items=menu_items)


