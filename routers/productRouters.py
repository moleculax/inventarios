# IMPORTAMOS LIBRERIAS
from fastapi import APIRouter, HTTPException
from connect.conexion import DbDep
from models.productModel import Product
from schemas.productSchema import ProductCreate, ProductResponse  # <-- Sin "inventarios."
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

router = APIRouter(
    prefix="/products", # ESTO DEFINE EL PREFIJO DE LA RUTA PARA ESTE ROUTER
    tags=["Productos"], # ESTO DEFINE LA ETIQUETA PARA AGRUPAR LAS RUTAS EN LA DOCUMENTACIÓN
    responses={404: {"description": "No encontrado"}}, # ESTO DEFINE UNA RESPUESTA POR DEFECTO PARA LOS CÓDIGOS DE ESTADO 404
)

#TRAE TODOS LOS PRODUCTOS
@router.get("/")
def listar_productos(db: DbDep):
    query = "SELECT * FROM product"
    try:
        resultado = db.execute(text(query)).mappings().all()
        respuesta = [
            {
              "estado": True,
              "error": False,
              "productos": resultado
            }
        ]
        return respuesta
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al obtener los productos")


# TRAE UN PRODUCTO POR SU ID
@router.get("/{product_id}")
def get_product(product_id: int, db: DbDep):
    if product_id <= 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    try:
        query = text("SELECT * FROM product WHERE id_product = :product_id")
        resultado = db.execute(query, {"product_id": product_id}).mappings().first()

        if not resultado:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        return [
            {
                "estado": True,
                "error": False,
                "producto": resultado
            }
        ]
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al obtener el producto")




# CREA UN NUEVO PRODUCTO
@router.post("/", status_code=201)
def crear_producto(producto: ProductCreate, db: DbDep):
    try:
        new_product = Product(**producto.model_dump())
        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        lastInserted = new_product.id_product
        if lastInserted and lastInserted > 0:
            estado = True
            error = False
        else:
            estado = False
            error = True
            lastInserted = 0

        respuesta = [
            {
                "estado": estado,
                "error": error,
                "id_product": lastInserted,
                "name": new_product.name,
                "description": new_product.description,
                "price": new_product.price,
                "quantity": new_product.quantity
            }
        ]
        return respuesta

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al insertar el producto")

# UPDATEA UN PRODUCTO EXISTENTE
@router.put("/{product_id}")
def actualizar_producto(product_id: int, producto: ProductCreate, db: DbDep):
    try:
        existing_product = db.query(Product).filter(Product.id_product == product_id).first()
        if not existing_product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        # Actualiza los campos del producto existente
        existing_product.name = producto.name
        existing_product.description = producto.description
        existing_product.price = producto.price
        existing_product.quantity = producto.quantity

        db.commit()
        db.refresh(existing_product)

        respuesta = [
            {
                "estado": True,
                "error": False,
                "id_product": existing_product.id_product,
                "name": existing_product.name,
                "description": existing_product.description,
                "price": existing_product.price,
                "quantity": existing_product.quantity
            }
        ]
        return respuesta

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar el producto")

# ELIMINA UN PRODUCTO EXISTENTE
@router.delete("/{product_id}")
def eliminar_producto(product_id: int, db: DbDep):
    try:
        existing_product = db.query(Product).filter(Product.id_product == product_id).first()
        if not existing_product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        db.delete(existing_product)
        db.commit()

        respuesta = [
            {
                "estado": True,
                "error": False,
                "message": "Producto eliminado correctamente"
            }
        ]
        return respuesta

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar el producto")

# CHECK STOCK DE UN PRODUCTO
@router.get("/{product_id}/check-stock")
def check_stock(product_id: int, db: DbDep):
    try:
        existing_product = db.query(Product).filter(Product.id_product == product_id).first()
        if not existing_product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        in_stock = existing_product.quantity > 0
        available_quantity = existing_product.quantity

        respuesta = [
            {
                "estado": True,
                "error": False,
                "id_product": existing_product.id_product,
                "name": existing_product.name,
                "in_stock": in_stock,
                "available_quantity": available_quantity
            }
        ]
        return respuesta

    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al verificar el stock del producto")
