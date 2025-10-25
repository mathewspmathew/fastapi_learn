from pydantic import BaseModel, Field

class Icecream(BaseModel):
    id: int
    name:str = Field(..., description='Name of the icecream')
    price: float=Field(...,gt=0, description='Flavour of icecream')
    available : bool=Field(..., description='Is it available')
    
    