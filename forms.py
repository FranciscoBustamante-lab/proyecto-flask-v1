from wtforms import FloatField, IntegerField, StringField
from wtforms.validators import DataRequired, NumberRange, Length
from flask_wtf import FlaskForm

class Form1(FlaskForm):
    nota1 = FloatField('Nota 1:', validators=[DataRequired(message="Ingrese la nota"), NumberRange(min=10, max=70, message="Ingrese numero decimal entre 10 y 70")])
    nota2 = FloatField('Nota 2:', validators=[DataRequired(message="Ingrese la nota"), NumberRange(min=10, max=70, message="Ingrese numero decimal entre 10 y 70")])
    nota3 = FloatField('Nota 3:', validators=[DataRequired(message="Ingrese la nota"), NumberRange(min=10, max=70, message="Ingrese numero decimal entre 10 y 70")])
    asistencia = IntegerField('Asistencia (%):', validators=[DataRequired(message="Ingrese la asistencia"), NumberRange(min=0, max=100, message="Ingrese un valor entre 0 y 100")])

class Form2(FlaskForm):
    nombre1 = StringField('Nombre 1:', validators=[DataRequired(message="Ingrese el primer nombre"), Length(min=1, max=100, message="El nombre debe tener entre 1 y 100 caracteres")])
    nombre2 = StringField('Nombre 2:', validators=[DataRequired(message="Ingrese el segundo nombre"), Length(min=1, max=100, message="El nombre debe tener entre 1 y 100 caracteres")])
    nombre3 = StringField('Nombre 3:', validators=[DataRequired(message="Ingrese el tercer nombre"), Length(min=1, max=100, message="El nombre debe tener entre 1 y 100 caracteres")])
