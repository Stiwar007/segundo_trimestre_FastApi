from itertools import product

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
# Crear una instancia de la app FastAPI


class Producto(BaseModel):
    nombre: str
    costo: float
    categoria: str
    stock: int
    peso: float
    precio_venta: float


productos_db = {
    1: Producto(
        nombre="Laptop Lenovo",
        costo=1200.00,
        categoria="Tecnología",
        stock=10,
        peso=1.5,
        precio_venta=1500.00
    ),
    2: Producto(
        nombre="Mouse Logitech",
        costo=50.00,
        categoria="Accesorios",
        stock=100,
        peso=0.2,
        precio_venta=80.00
    )
}

app = FastAPI()


@app.get("/")
def read_index():
    return "Hello, esta es mi primera aplicación con FastAPI"


@app.get("/productos/{id}")
def mostrar_producto(id: int):
    if id not in productos_db:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    producto = productos_db.get(id)

    return {"data": producto}


@app.post("/productos/")
def crear_producto(producto: Producto):
    productos_db.update({len(productos_db) + 1: producto})
    return {
        "message": f"El producto '{producto.nombre}' fue creado exitosamente.",
        "data": producto
    }


@app.delete("/productos/{id}")
def eliminar_producto(id: int):
    if id not in productos_db:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    producto_eliminado = productos_db.pop(id)
    return {
        "message": f"El producto '{producto_eliminado.nombre}' fue eliminado exitosamente.",
        "id": id
    }


@app.get("/productos/")
def listar_productos():
    return {"data": productos_db}


@app.put("/productos/{id}")
def actualizar_producto(id: int, producto: Producto):
    if id not in productos_db:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    producto_actualizado = productos_db.get(id)
    productos_db.update({id: producto})

    return {
        "message": f"El producto '{producto_actualizado.nombre}' fue actualizado exitosamente.",
        "data": producto
    }
