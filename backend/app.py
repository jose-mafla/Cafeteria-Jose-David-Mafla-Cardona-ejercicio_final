from flask import Flask, render_template, request

app = Flask(__name__, template_folder="../frontend")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pedido", methods=["POST"])
def pedido():
    nombre = request.form["nombre"]
    producto = request.form["producto"].lower() 
    cantidad_texto = request.form["cantidad"]
    
    # Diccionario de precios (backend)
    precios = {
        "café": 3000,
        "té": 2500,
        "jugo": 4000,
        "granizado": 10000
    }

    try:
        cantidad = int(cantidad_texto)

        if not nombre.strip():
                return render_template("resultado.html", 
                    clase="mensaje-rechazado", 
                    mensaje="Pedido rechazado: El nombre es obligatorio y no puede contener solo espacios.")

        if cantidad < 1 or cantidad > 7:
            return render_template("resultado.html", 
                                   clase="mensaje-rechazado", 
                                   mensaje="Pedido rechazado: La cantidad debe ser entre 1 y 7.")

       
        if producto not in precios:
            return render_template("resultado.html", 
                                   clase="mensaje-rechazado", 
                                   mensaje="Pedido rechazado: Producto no válido (elija café, té, jugo o granizado).")

        # Cálculo y guardado
        total = precios[producto] * cantidad
        
        archivo = open("pedidos.txt", "a")
        archivo.write(f"Cliente: {nombre} /// Producto: {producto} /// Cantidad: {cantidad} /// Total: {total}\n")
        archivo.close()

        return render_template("resultado.html", 
                               clase="mensaje-aprobado", 
                               mensaje=f"Pedido aprobado. Total a pagar: ${total}")

    except:
        return render_template("resultado.html", 
                               clase="mensaje-rechazado", 
                               mensaje="Pedido rechazado: La cantidad debe ser un número válido.")

if __name__ == "__main__":
    app.run(debug=True)