from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from schemas import ProductCreate, ProductUpdate
import database_models
from database import SessionLocal, engine
from models import Product

database_models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# list of products with 4 products like phones, laptops, pens, tables
products = [
    Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]

product = Product(id=5, name="Chair", description="A comfortable chair", price=89.99, quantity=15)




def init_db():
    db = SessionLocal()

    existing_count = db.query(database_models.Product).count()

    if existing_count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
        print("Database initialized with sample products.")
        
    db.close()

init_db()    

@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(database_models.Product).all()
    return products


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product:
        return product
    return {"error": "Product not found"}

# @app.post("/products/")
# def create_product(product: Product, db: Session = Depends(get_db)):
#     db.add(database_models.Product(**product.model_dump()))
#     db.commit()
#     return {"message": "Product created successfully", "product": product}

# @app.put("/products/{product_id}")

# @app.put("/products/{product_id}")
# def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
#     db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
#     if not db_product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     db_product.name = product.name
#     db_product.description = product.description
#     db_product.price = product.price
#     db_product.quantity = product.quantity
#     db.commit()
#     db.refresh(db_product)
#     return {"message": "Product updated successfully", "product": db_product}
@app.post("/products/")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = database_models.Product(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {
        "message": "Product created successfully",
        "product": new_product
    }


@app.put("/products/{product_id}")
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == product_id
    ).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity
    db.commit()
    db.refresh(db_product)
    return {"message": "Updated", "product": db_product}




@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}

@app.delete("/products/by-name/{product_name}")
def delete_product_by_name(product_name: str, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.name == product_name).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}