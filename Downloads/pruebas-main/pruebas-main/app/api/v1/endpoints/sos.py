from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.services.email import email_service
from app.models.user import User

router = APIRouter()


@router.get("/resources", response_model=list[dict])
def list_resources():
    """Lista de recursos de ayuda disponibles"""
    return [
        {
            "nombre": "Línea Nacional de Emergencias",
            "tipo": "Teléfono",
            "contacto": "123",
            "region": "Colombia",
        },
        {
            "nombre": "Bienestar Universitario",
            "tipo": "Correo",
            "contacto": "bienestar@ucatolica.edu.co",
            "region": "Universidad",
        },
    ]


@router.post("/send-urgency")
def send_urgency_email(
    urgency_data: dict = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Envía un correo de urgencia a Bienestar Universitario
    """
    try:
        urgency_type = urgency_data.get("urgency_type", "No especificado")
        message = urgency_data.get("message", "")
        safe_situation = urgency_data.get("safe_situation", "No especificado")
        timestamp = urgency_data.get("timestamp", "")
        
        # Validar que hay mensaje
        if not message:
            raise HTTPException(
                status_code=400,
                detail="El mensaje es requerido"
            )
        
        # Preparar información del estudiante
        student_info = {
            "nombre": current_user.nombre,
            "apellido": current_user.apellido,
            "identificacion": current_user.identificacion,
            "email": current_user.email,
            "programa": current_user.programa,
            "semestre": current_user.semestre,
            "telefono": getattr(current_user, 'telefono', 'No registrado')
        }
        
        # Enviar el email usando el nuevo método
        email_service.send_urgency_notification(
            student_info=student_info,
            urgency_type=urgency_type,
            message=message,
            safe_situation=safe_situation,
            timestamp=timestamp
        )
        
        print(f"✅ Solicitud de urgencia enviada - Usuario: {current_user.email}")
        
        return {
            "success": True,
            "message": "Solicitud de urgencia enviada correctamente"
        }
        
    except Exception as e:
        print(f"❌ Error al enviar correo de urgencia: {e}")
        raise HTTPException(
            status_code=500,
            detail="Error al enviar la solicitud de urgencia"
        )