from pydantic import BaseModel,Field,AnyUrl,field_validator,model_validator,computed_field
# field_validator and model_validator used for validation 
# computed_field make a measured field 
from typing import Annotated,Optional,List,Literal
from uuid import UUID

from datetime import datetime


class Product(BaseModel):
    id:UUID

    sku:Annotated[str ,Field(
        min_length=6,
        max_length=36,
        description='Stock keeping unit',
        examples=['XIAO-359GB-001', 'REAL-135GB-002']

    )]
    
    name:Annotated[
        str,
        Field(
            min_length=3,
            max_length=80,
            title="Product Name",
            description='Readable product name (3-80 chars).',
            examples=['Realme Model Air','Samsung Model Max']

        )
    ]

    description: Annotated[
        str,
        Field(max_length=200, description="Short product description"),
    ]

    category: Annotated[
        str,
        Field(
            min_length=3,
            max_length=30,
            description="Category like mobiles/laptops/electronics/accessories",
            examples=["mobiles", "laptops"],
        ),
    ]

    brand: Annotated[
        str,
        Field(min_length=2, max_length=40, examples=["Xiaomi", "Apple"]),
    ]

    price: Annotated[float, Field(gt=0, strict=True, description="Base price (INR)")]
    currency: Literal["INR"] = "INR"

    discount_percent: Annotated[
        int,
        Field(ge=0, le=90, description="Discount in percent (0-90)"),
    ] = 0

    stock: Annotated[int, Field(ge=0, description="Available stock (>=0)")]
    is_active: Annotated[bool, Field(description="Is product active?")]

    rating: Annotated[
        float,
        Field(ge=0, le=5, strict=True, description="Rating out of 5"),
    ]
    tags: Annotated[
        Optional[List[str]],
        Field(default=None, max_length=10, description="Up to 10 tags"),
    ]
    image_urls: Annotated[
        List[AnyUrl],
        Field(max_length=1, description="At least 1 image url"),
    ]

    created_at:datetime
    
    
    @field_validator('sku',mode='after')
    @classmethod
    def validate_for_sku(cls ,value:str):
        if "-" not in value:
            raise ValueError('sku must have - like this XIAO-359GB-001 ')
        
        
        last =value.split("-")[-1]
        if not (len(last)==3 and last.isdigit()):
            raise ValueError('sku must end with 3 digits like this 123')
        
        return value
    
    
    @model_validator(mode='after')
    @classmethod
    def validate_business_rules(cls ,model:"Product"):
        if model.stock == 0 and model.is_active is True:
            raise ValueError('If stock is 0 is_active must be false')
        
        if model.discount_percent >0 and model.rating ==0:
            raise ValueError('If discount_percent >0 then product must have rating')
        return model
    
    
    @computed_field
    @property
    def final_price(self)->float:
        return round(self.price *(1 - self.discount_percent / 100) , 2)
    
    