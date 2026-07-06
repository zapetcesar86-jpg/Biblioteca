import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def inicializar_base_datos():
    conexion = sqlite3.connect("libros_db.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

@app.route("/")
def index():
    conexion = sqlite3.connect("libros_db.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT id, titulo, autor FROM libros")
    todos_los_libros = cursor.fetchall()
    conexion.close()
    
    # Construimos el contenido de la tabla como texto HTML puro
    filas_html = ""
    for libro in todos_los_libros:
        filas_html += f"""
        <tr align="center">
            <td>{libro[0]}</td>
            <td align="left">{libro[1]}</td>
            <td align="left">{libro[2]}</td>
        </tr>
        """
    
    # Si no hay libros, mandamos un mensaje elegante dentro de la tabla
    if not todos_los_libros:
        filas_html = '<tr><td colspan="3" align="center">No hay libros registrados aun.</td></tr>'
        
    # Pasamos la estructura HTML lista al archivo index.html
    return render_template("index.html", tabla_libros=filas_html)

@app.route("/registrar", methods=["POST"])
def registrar():
    titulo = request.form.get("titulo").strip()
    autor = request.form.get("autor").strip()
    
    if titulo and autor:
        conexion = sqlite3.connect("libros_db.db")
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO libros (titulo, autor) VALUES (?, ?)", (titulo, autor))
        conexion.commit()
        conexion.close()
        
    return redirect("/")

if __name__ == "__main__":
    inicializar_base_datos()
    app.run(debug=True)
