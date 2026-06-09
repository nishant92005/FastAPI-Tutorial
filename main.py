from fastapi import FastAPI,HTTPException,Query,Path

from dataHandle import load_products
from pydantic import BaseModel,Field
from typing import Annotated

from schema.products import Product
app =FastAPI()


# static route 
@app.get("/")
def root():
    return {"message":"API ban gi.."}


# dynamic route..
# @app.get("/products/{id}")
# def get_products(id:int):
#     products=["laptop","mouse","keyboard","cooling pad","cable"]
#     return products[id] if products[id] else HTTPException(status_code=404 ,detail="no product found")


@app.get("/productsf")
def get_data_by_product_name(
    name: str = Query(
        default=None,
        description="search by case insensetive",
        min_length=1,
        max_length=50
    ),
    sort_by_prize: bool = Query(default=False, description="Sort products by prize"),
    order: str = Query(default="asc", description="Sort order when sorted by prize by asc/desc"),
    limit:int = Query(
        default=5,
        ge=1,
        le =100,
        description="no. of items..."

    ),
    offset:int =Query(
        default=0,
        ge=0,
        description="Pagination......"
    )



):
    products = load_products()
    filtered = products

    if name:
        needle = name.strip().lower()
        filtered = [p for p in products if needle in p.get("name", "").lower()]

        if not filtered:
            raise HTTPException(status_code=404, detail=f"Item not found: {name}")

    if sort_by_prize:
        reverse = order.lower() == "desc"
        filtered = sorted(filtered, key=lambda p: p.get("price", 0), reverse=reverse)

    total_matches = len(filtered)

    # without pagination filtered = filtered[0 : limit]

    filtered = filtered[offset : offset+limit]

    return {"total": total_matches,"items after filter":len(filtered), "items": filtered }





@app.get('/products/{product_id}')
def get_product_by_id(product_id:str=Path(
    min_length=36,
    max_length=36,
    description='search product by id',
    example='0005a4ea-ce3f-4dd7-bee0-f4ccc70fea6a'

)):
    products =load_products()

    for p in products:
        if p['id'] ==product_id:
            return p
        
    raise HTTPException(status_code=404 ,detail='item not found')



@app.post('/products',status_code=201)
def create_product(product:Product):
    return product




