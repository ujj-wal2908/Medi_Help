from flask import Flask , render_template 
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

from dotenv import load_dotenv
load_dotenv()




basedir = os.path.abspath(os.path.dirname(__file__)) #I am fetching the absolute path of the file so If I am moving it anywhere else It dosen't get break.

# Here I Am initialiizing the Flask app (the __name__ takes the name of the script and pass it in the Flask and name it equal to app)
app = Flask(__name__)

# This is the secret key that is being fetched by the os module form the envirnment file(.env). This is used for session security.
app.config['SECRET_KEY'] = os.environ.get('SUPER_SECRET_BAAT')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database', 'hospital.db') # Setting the database URI 

db = SQLAlchemy(app) # we are passing the flask app and creating a DB object that is the main point of all the operation on the database.



from controllers import *

# This block ensures the following code runs only when you execute the script directly
if __name__ == '__main__':
    # The 'debug=True' argument enables Flask's debugger for development.
    app.run(debug=True)