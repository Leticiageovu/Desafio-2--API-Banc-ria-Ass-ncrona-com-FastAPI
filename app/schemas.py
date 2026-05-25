from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import List, Optional

# Security Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# User Schemas
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# Transaction Schemas
class TransactionBase(BaseModel):
    amount: float = Field(gt=0, description="O valor deve ser maior que zero")

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int
    type: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

# Account & Statement Schemas
class AccountResponse(BaseModel):
    id: int
    balance: float
    model_config = ConfigDict(from_attributes=True)

class StatementResponse(BaseModel):
    balance: float
    transactions: List[TransactionResponse]
