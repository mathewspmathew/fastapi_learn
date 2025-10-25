from fastapi import FastAPI
from models import Products

app = FastAPI()

products = [
    Products(id=1,name='milk',price=25,stock=3),
    Products(id=2,name='curd',price=26,stock=5),
]


@app.get("/products")
def get_all_products():
    return products


@app.get('/product/{id}')
def get_product(id: int): 
    for product in products:
        if product.id == id:
            return product
    else:
        return 'product not found'

@app.post('/product')
def add_product(product: Products):
    for i in products:
        if i.id == product.id:
            return 'product already exists'
    
    products.append(product)
    return product

@app.put('/product{id}')
def update_product(id: int, product: Products):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return 'changed successfully'
        
    return 'wrong product id'

@app.delete('/product')
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return 'product deleted'
        
    return 'product not deleted'