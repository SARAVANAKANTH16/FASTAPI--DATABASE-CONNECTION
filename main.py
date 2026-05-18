from fastapi import Depends,FastAPI
from database import session,engine
from fastapi.middleware.cors import CORSMiddleware
from models import Product
import database_models
from sqlalchemy.orm import Session

  


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)


database_models.Base.metadata.create_all(bind=engine)


products = [
Product(id = 1, name = "Phone", description = "Budget phone", price = 99, quantity = 10),
Product(id = 2, name = "Laptop", description = "Gaming laptop", price = 799, quantity = 5),
Product(id = 3, name = "Headphones", description = "Wireless headphones", price = 49, quantity = 20),
Product(id = 4, name = "Smartwatch", description = "Fitness smartwatch", price = 149, quantity = 15)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit();

init_db()

@app.get("/products")
def get_all_products(db : Session = Depends(get_db)):
   # db = session()
    #db.query()
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id : int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"
    #for product in products:
    #    if product.id == id:
    #        return product
    #return "product not found"

@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    #products.append(product)
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product")
def update_product(id : int, product : Product,db : Session = Depends(get_db)):

    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()

    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product Updated"
    else:
        return "No product found"
    #for i in range(len(products)):
    #    if products[i].id == id:
    #        products[i] = product
    #        return "Product Added Successfully"
    #return "No product found"

@app.delete("/product")
def delete_product(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "No product found"
    #for i in range(len(products)):
    #    if(products[i].id == id):
    #        del products[i]
    #        return "Product Deleted"
    #return "No product found"

@app.get("/")
def greet():
    return "Welcome to Telusko trac"
