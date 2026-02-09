from typing import Optional
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    """Schema para registro de usuario."""
    email: EmailStr
    password: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "usuario@ejemplo.com",
                "password": "miPassword123"
            }
        }


class UserLogin(BaseModel):
    """Schema para login de usuario."""
    email: EmailStr
    password: str


class Token(BaseModel):
    """Schema para respuesta de autenticación."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema para datos dentro del token JWT."""
    email: Optional[str] = None


class UserResponse(BaseModel):
    """Schema para respuesta de usuario (sin password)."""
    id: int
    email: str
    
    class Config:
        from_attributes = True  # Permite convertir desde modelo SQLAlchemy
