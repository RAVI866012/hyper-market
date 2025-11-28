# backend/app/schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from enum import Enum
from datetime import datetime


class UserRole(str, Enum):
    customer = "customer"
    vendor = "vendor"
    admin = "admin"


class DeliveryType(str, Enum):
    delivery = "delivery"
    pickup = "pickup"


class OrderStatus(str, Enum):
    pending = "pending"
    accepted = "accepted"
    packed = "packed"
    delivering = "delivering"
    completed = "completed"
    cancelled = "cancelled"


# ---------- User ----------

class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str
    role: UserRole = UserRole.customer


class UserOut(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        orm_mode = True


# ---------- Auth ----------

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None
    role: Optional[UserRole] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ---------- Shop ----------

class ShopBase(BaseModel):
    name: str
    shop_type: Optional[str] = None
    address: str
    latitude: float
    longitude: float
    radius_km: float = 5.0
    open_time: Optional[str] = None
    close_time: Optional[str] = None


class ShopCreate(ShopBase):
    pass


class ShopOut(ShopBase):
    id: int
    owner_id: int
    is_approved: bool
    is_active: bool

    class Config:
        orm_mode = True


# ---------- Product ----------

class ProductBase(BaseModel):
    name: str
    category: Optional[str] = None
    price: float
    description: Optional[str] = None
    image_url: Optional[str] = None
    stock_qty: int
    is_in_stock: bool = True


class ProductCreate(ProductBase):
    shop_id: int


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    stock_qty: Optional[int] = None
    is_in_stock: Optional[bool] = None


class ProductOut(ProductBase):
    id: int
    shop_id: int

    class Config:
        orm_mode = True


# ---------- Orders ----------

class CartItem(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    shop_id: int
    delivery_type: DeliveryType
    delivery_address: str
    items: List[CartItem]


class OrderItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    price_at_time: float

    class Config:
        orm_mode = True


class OrderOut(BaseModel):
    id: int
    customer_id: int
    shop_id: int
    total_amount: float
    delivery_type: DeliveryType
    delivery_address: str
    status: OrderStatus
    created_at: datetime
    items: List[OrderItemOut]

    class Config:
        orm_mode = True
