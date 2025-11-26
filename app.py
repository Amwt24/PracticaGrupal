from flask import Flask, render_template, abort

app = Flask(__name__)

# Ruta para el menú principal (Tu responsabilidad)
@app.route('/')
def home():
    return render_template('index.html')

# Ruta dinámica para los grupos (Ej: /grupo/1, /grupo/6)
@app.route('/grupo/<int:numero_grupo>')
def grupo(numero_grupo):
    # Validamos que solo sean grupos del 1 al 6
    if 1 <= numero_grupo <= 6:
        try:
            # Busca el archivo templates/indexG{n}.html
            return render_template(f'indexG{numero_grupo}.html')
        except:
            # Si el archivo no existe aún (el grupo no lo subió)
            return f"El Grupo {numero_grupo} aún no ha subido su presentación.", 404
    else:
        # Si ponen grupo 7 o 0
        abort(404)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)