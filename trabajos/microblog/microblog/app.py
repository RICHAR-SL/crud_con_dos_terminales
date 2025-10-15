# app.py
from microblog import create_app, db

# Crear la instancia principal de la aplicación
app = create_app()

# Crear las tablas de la base de datos si no existen
with app.app_context():
    db.create_all()

# Punto de entrada del servidor
if __name__ == "__main__":
    app.run(debug=True)
    
    

