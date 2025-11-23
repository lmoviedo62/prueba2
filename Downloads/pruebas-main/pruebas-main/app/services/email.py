from email.message import EmailMessage
import smtplib
from typing import Optional

from app.core.config import settings


class EmailService:
    """
    Servicio de correo (Patrón: Service Layer / Singleton por módulo).
    Se encarga de toda la lógica de envío de correos.
    """

    def __init__(self):
        self.host = settings.SMTP_HOST
        self.port = settings.SMTP_PORT
        self.username = settings.SMTP_USER
        self.password = settings.SMTP_PASSWORD
        self.use_tls = True

    def _send_email(
        self,
        to_email: str,
        subject: str,
        body: str,
        reply_to: Optional[str] = None,
    ) -> None:
        msg = EmailMessage()
        msg["From"] = self.username
        msg["To"] = to_email
        msg["Subject"] = subject
        if reply_to:
            msg["Reply-To"] = reply_to
        msg.set_content(body)

        with smtplib.SMTP(self.host, self.port) as server:
            if self.use_tls:
                server.starttls()
            server.login(self.username, self.password)
            server.send_message(msg)

    # --- Correos específicos para Serena ---

    def send_welcome_email(self, to_email: str, nombre: str) -> None:
        subject = "Bienvenido(a) a Serena 💜"
        body = (
            f"Hola {nombre},\n\n"
            "Gracias por registrarte en Serena, la plataforma de apoyo emocional "
            "para estudiantes de la Universidad Católica de Colombia.\n\n"
            "Desde ahora podrás usar el chat de apoyo, ejercicios de respiración "
            "y recursos de ayuda.\n\n"
            "Un abrazo,\n"
            "Equipo Serena"
        )
        self._send_email(to_email, subject, body)

    def send_sos_email(self, to_email: str, nombre: str, motivo: str) -> None:
        subject = "Solicitud de ayuda inmediata (Serena)"
        body = (
            f"Estudiante: {nombre}\n"
            f"Correo: {to_email}\n\n"
            f"Motivo reportado:\n{motivo}\n\n"
            "Por favor contactar a la mayor brevedad posible."
        )
        destinatario_bienestar = settings.SOS_EMAIL_DEST
        self._send_email(destinatario_bienestar, subject, body, reply_to=to_email)

    def send_password_reset_email(self, to_email: str, nombre: str, reset_token: str) -> None:
        """
        🆕 Envía correo con enlace de recuperación de contraseña
        """
        subject = "Recuperación de contraseña - Serena 🔒"
        
        # URL del enlace de recuperación (ajusta según tu dominio)
        reset_url = f"http://127.0.0.1:8000/reset-password?token={reset_token}"
        
        body = (
            f"Hola {nombre},\n\n"
            "Recibimos una solicitud para restablecer la contraseña de tu cuenta en Serena.\n\n"
            "Para crear una nueva contraseña, haz clic en el siguiente enlace:\n"
            f"{reset_url}\n\n"
            "⚠️ Este enlace es válido por 1 hora.\n\n"
            "Si no solicitaste este cambio, puedes ignorar este correo y tu contraseña permanecerá sin cambios.\n\n"
            "Equipo Serena 💜\n"
            "Universidad Católica de Colombia"
        )
        self._send_email(to_email, subject, body)

    def send_urgency_notification(
        self,
        student_info: dict,
        urgency_type: str,
        message: str,
        safe_situation: str,
        timestamp: str
    ) -> None:
        """
        🆕 Envía notificación de urgencia a Bienestar Universitario
        
        Args:
            student_info: Diccionario con información del estudiante
            urgency_type: Tipo de urgencia seleccionado
            message: Mensaje del estudiante
            safe_situation: Si está en lugar seguro
            timestamp: Fecha y hora de la solicitud
        """
        
        # Determinar si es crítico
        is_critical = (
            "suicida" in urgency_type.lower() or 
            "autolesión" in urgency_type.lower() or 
            "No," in safe_situation or
            "❌" in safe_situation
        )
        
        priority = "🔴 CRÍTICA - ACCIÓN INMEDIATA" if is_critical else "🟡 URGENTE"
        
        subject = f"🆘 {priority} - {student_info.get('nombre')} {student_info.get('apellido')}"
        
        # Cuerpo del email en texto plano
        body = f"""
═══════════════════════════════════════════════════════════
🆘 SOLICITUD DE ATENCIÓN URGENTE - SERENA
═══════════════════════════════════════════════════════════

⚠️ NIVEL DE PRIORIDAD: {priority}

{'🔴 ATENCIÓN INMEDIATA REQUERIDA' if is_critical else ''}
{'Esta solicitud requiere contacto urgente con el estudiante.' if is_critical else ''}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 INFORMACIÓN DEL ESTUDIANTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Nombre completo: {student_info.get('nombre')} {student_info.get('apellido')}
Identificación: {student_info.get('identificacion')}
Correo electrónico: {student_info.get('email')}
Teléfono: {student_info.get('telefono', 'No registrado')}
Programa: {student_info.get('programa')}
Semestre: {student_info.get('semestre')}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🆘 DETALLES DE LA URGENCIA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Tipo de urgencia:
{urgency_type}

¿Está en lugar seguro?
{safe_situation}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💬 MENSAJE DEL ESTUDIANTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{message}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 FECHA Y HORA DE SOLICITUD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{timestamp}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 ACCIONES RECOMENDADAS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

- Contactar al estudiante por correo o teléfono lo antes posible
- Evaluar nivel de riesgo y necesidad de intervención inmediata
- Coordinar seguimiento con el equipo de Bienestar
- Documentar la intervención realizada
{f'• 🔴 PRIORIDAD MÁXIMA: Contacto en menos de 1 hora' if is_critical else ''}

═══════════════════════════════════════════════════════════
Este mensaje fue generado automáticamente por Serena
Sistema de Apoyo Emocional - Universidad Católica de Colombia
═══════════════════════════════════════════════════════════
        """
        
        # Enviar al correo de bienestar
        self._send_email(
            to_email=settings.WELCOME_EMAIL_DEST,  # bienestaruccpi@gmail.com
            subject=subject,
            body=body,
            reply_to=student_info.get('email')
        )


# Instancia única (Singleton a nivel de módulo)
email_service = EmailService()