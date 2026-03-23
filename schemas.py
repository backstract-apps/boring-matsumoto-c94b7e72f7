from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: int
    order_date: Optional[datetime.time]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: int
    order_date: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    product_name: str
    price: Any
    stock: Optional[Union[int, float]]=None


class ReadProducts(BaseModel):
    product_name: str
    price: Any
    stock: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str
    created_at: Optional[datetime.time]=None
    phone: Optional[str]=None
    password: Optional[str]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    created_at: Optional[datetime.time]=None
    phone: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True




# Query Parameter Validation Schemas

class PostAgentCodeblockQueryParams(BaseModel):
    """Query parameter validation for post_agent_codeblock"""
    system_prompt: Optional[str] = Field(None)
    user_prompt: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
