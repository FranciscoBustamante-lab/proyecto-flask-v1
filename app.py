from flask import Flask, render_template, flash
import forms

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui-cambiar-en-produccion'


@app.route('/') 
def home():
    return render_template('index.html')


@app.route('/formulario1', methods=['GET', 'POST'])
def formulario1():
    form = forms.Form1()
    if form.validate_on_submit():
        nota_1 = form.nota1.data
        nota_2 = form.nota2.data
        nota_3 = form.nota3.data
        asistencia = form.asistencia.data
        promedio = round((nota_1 + nota_2 + nota_3) / 3, 1)
        estado = ""
        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
        return render_template('formulario1.html', form=form, estado=estado, promedio=promedio)

    return render_template('formulario1.html', form=form)

@app.route('/formulario2', methods=['GET', 'POST'])
def formulario2():
    form = forms.Form2()
    if form.validate_on_submit():
        nombre_1 = form.nombre1.data.strip()
        nombre_2 = form.nombre2.data.strip()
        nombre_3 = form.nombre3.data.strip()
        
        # Verificar que los nombres sean diferentes (sin distinguir mayúsculas/minúsculas)
        nombres_lower = [nombre_1.lower(), nombre_2.lower(), nombre_3.lower()]
        if len(set(nombres_lower)) != 3:
            # Si hay nombres duplicados, mostrar mensaje de error
            flash('Los tres nombres deben ser diferentes', 'error')
            return render_template('formulario2.html', form=form)
        
        # Encontrar el nombre más largo
        nombres_con_longitud = [
            (nombre_1, len(nombre_1)),
            (nombre_2, len(nombre_2)),
            (nombre_3, len(nombre_3))
        ]
        nombre_mas_largo, cantidad_caracteres = max(nombres_con_longitud, key=lambda x: x[1])
        
        return render_template('formulario2.html', form=form, nombre_mas_largo=nombre_mas_largo, cantidad_caracteres=cantidad_caracteres)
    
    return render_template('formulario2.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)