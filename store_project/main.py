from fastapi import Depends, FastAPI
from models import Products
import database_models
from database import engine,SessionLocal
from sqlalchemy.orm import Session


app = FastAPI()

database_models.Base.metadata.create_all(bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

products = [
    Products(id=1,name='milk',price=25,stock=3),
    Products(id=2,name='curd',price=26,stock=5),
]

def init_db():

    db = SessionLocal()
    count = db.query(database_models.Products).count
    if count == 0:
        for product in products:
            db.add(database_models.Products(**product.model_dump()))
        db.commit()

init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(database_models.Products).all()
    return products


@app.get('/product/{id}')
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if product:
        return product
    else:
        return 'product not found'

@app.post('/product')
def add_product(product: Products, db: Session = Depends(get_db) ):
    db.add(database_models.Products(**product.model_dump()))
    db.commit()
    return product

@app.put('/product')
def update_product(id: int, product: Products, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if product:
        db_product.name = product.name
        db_product.price = product.price
        db_product.stock = product.stock
        db.commit()    
        
        return 'changed successfully'
    else:  
        return 'product not found'

@app.delete('/product')
def delete_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return 'product not deleted'
