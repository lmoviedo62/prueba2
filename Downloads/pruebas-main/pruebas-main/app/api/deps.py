from typing import Generator, Annotated, Optional

from fastapi import Depends, HTTPException, status, Header
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.services.auth import decode_token
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
    authorization: Optional[str] = Header(None),
    token: Annotated[str | None, Depends(oauth2_scheme)] = None,
    db: Annotated[Session, Depends(get_db)] = None,
) -> User:
    """
    Obtiene el usuario actual del token JWT.
    Soporta tanto el header Authorization como OAuth2.
    """
    # Intentar obtener el token del header Authorization primero
    final_token = None
    
    if authorization and authorization.startswith("Bearer "):
        final_token = authorization.replace("Bearer ", "")
    elif token:
        final_token = token
    
    if not final_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="No se proporcionó token de autenticación"
        )
    
    # Decodificar el token
    payload = decode_token(final_token)
    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Token inválido o expirado"
        )

    email = payload["sub"]
    user: User | None = db.query(User).filter(User.email == email).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Usuario no encontrado"
        )
    
    return user