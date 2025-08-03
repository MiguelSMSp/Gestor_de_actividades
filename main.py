from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import db
from models import Tarea

app = Flask(__name__) #aqui es donde se encuentra nuestro servidor web


@app.route('/')
def home():
    todas_las_tareas = db.session.query(Tarea).all()
    return render_template('index.html', lista_de_tareas=todas_las_tareas)



@app.route('/crear-tarea', methods=['POST'])
def crear():
    tarea=Tarea(contenido=request.form['contenido_tarea'], categoria=request.form['categoria_tarea'], fecha_limite=request.form['fecha_limite_tarea'], hecha=False)

    try:
        tarea.fecha_limite=datetime.strptime(tarea.fecha_limite,'%Y-%m-%d')

    except ValueError:
        return redirect(url_for('home'))

    db.session.add(tarea)
    db.session.commit()
    return redirect(url_for('home'))


@app.route('/eliminar-tarea/<id>')
def eliminar(id):
    tarea=db.session.query(Tarea).filter_by(id=int(id)).delete()
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/tarea-hecha/<id>')
def hecha(id):
    tarea=db.session.query(Tarea).filter_by(id=int(id)).first()
    tarea.hecha=not(tarea.hecha)
    db.session.commit()
    return redirect(url_for('home'))


@app.route('/modificar-tarea/<int:id>', methods=['GET', 'POST'])
def modificar_tarea(id):
    tarea = db.session.query(Tarea).filter_by(id=id).first()
    if request.method == 'POST':
        nueva_descripcion = request.form['nueva_descripcion']
        nueva_fecha_limite = request.form['nueva_fecha_limite']
        tarea.contenido = nueva_descripcion

        if nueva_fecha_limite:
            tarea.fecha_limite = datetime.strptime(nueva_fecha_limite, '%Y-%m-%d')
        db.session.commit()
        return redirect(url_for('home'))
    
    return render_template('modificar_tarea.html', tarea=tarea)


if __name__=="__main__":
    db.Base.metadata.create_all(db.engine)
    app.run(debug=True) #esto hace que cuando reiniciemos o modifiquemos el codigo, nuestro servidor
                        #se reinicia solo
