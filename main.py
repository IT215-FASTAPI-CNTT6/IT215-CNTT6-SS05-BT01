# Gửi sp001 thay vì báo lỗi thì hệ thống vẫn tạo thành công mới tày chứ
# gửi sp002 cũng vậy thay vì quang lỗi ra thì nó tạo thêm cái y hệt luôn vch thật

# Sửa cho đúng nè
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Laptop Dell", "price": 15000000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse Logitech", "price": 350000, "stock": 50}
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    # Kiểm tra trùng mã sản phẩm
    for p in products:
        if p["code"] == product.code:
            raise HTTPException(status_code=400, detail="Mã sản phẩm đã tồn tại")
            
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    
    return {
        "message": "Create product successfully",
        "data": new_product
    }

# Giờ cứ nhập codde: SP001 (or SP002) là lụm nha