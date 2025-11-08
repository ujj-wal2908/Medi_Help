# forms.py

from flask_wtf import FlaskForm
# Add BooleanField to the imports
from wtforms import StringField, PasswordField, SubmitField, BooleanField 
from wtforms.validators import DataRequired, Email, EqualTo, Length

class RegistrationForm(FlaskForm):
    """
    A form for users to register a new account.
    """
    username = StringField('Username', 
                           validators=[DataRequired(), Length(min=4, max=25)])
    
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    
    password = PasswordField('Password', 
                             validators=[DataRequired(), Length(min=6)])
    
    confirm_password = PasswordField('Confirm Password',
                                     validators=[DataRequired(), EqualTo('password')])
    
    submit = SubmitField('Register')



class LoginForm(FlaskForm):
    """
    A form for users to log in.
    """
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    
    password = PasswordField('Password', 
                             validators=[DataRequired()])
    
    remember = BooleanField('Remember Me')
    
    submit = SubmitField('Login')