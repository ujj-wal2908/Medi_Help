# controllers.py

from flask import render_template, url_for, flash, redirect
from app import app, db
from forms import RegistrationForm
# Make sure to import your models if you need them later
# from models import User 

# This is your existing homepage route
@app.route('/')
def index():
    return render_template('index.html')

# This is the new route for the registration page
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    return render_template('register.html', title='Register', form=form)