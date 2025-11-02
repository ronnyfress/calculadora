"""
Validadores de datos
"""
import re
from email_validator import validate_email as email_validate, EmailNotValidError
from config import Config


def validate_email(email):
    """
    Valida el formato de un email
    
    Args:
        email (str): Email a validar
        
    Returns:
        tuple: (bool, str) - (es_valido, mensaje_error)
    """
    if not email:
        return False, "El email es requerido"
    
    try:
        # Validar y normalizar el email
        valid = email_validate(email)
        return True, valid.email
    except EmailNotValidError as e:
        return False, f"Email inválido: {str(e)}"


def validate_password(password):
    """
    Valida la fortaleza de una contraseña
    
    Args:
        password (str): Contraseña a validar
        
    Returns:
        tuple: (bool, str) - (es_valida, mensaje_error)
    """
    if not password:
        return False, "La contraseña es requerida"
    
    if len(password) < Config.MIN_PASSWORD_LENGTH:
        return False, f"La contraseña debe tener al menos {Config.MIN_PASSWORD_LENGTH} caracteres"
    
    if len(password) > Config.MAX_PASSWORD_LENGTH:
        return False, f"La contraseña no puede exceder {Config.MAX_PASSWORD_LENGTH} caracteres"
    
    # Verificar que contenga al menos una letra mayúscula
    if not re.search(r'[A-Z]', password):
        return False, "La contraseña debe contener al menos una letra mayúscula"
    
    # Verificar que contenga al menos una letra minúscula
    if not re.search(r'[a-z]', password):
        return False, "La contraseña debe contener al menos una letra minúscula"
    
    # Verificar que contenga al menos un número
    if not re.search(r'\d', password):
        return False, "La contraseña debe contener al menos un número"
    
    # Verificar que contenga al menos un carácter especial
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "La contraseña debe contener al menos un carácter especial (!@#$%^&*(),.?\":{}|<>)"
    
    return True, "Contraseña válida"


def validate_username(username):
    """
    Valida el formato de un username
    
    Args:
        username (str): Username a validar
        
    Returns:
        tuple: (bool, str) - (es_valido, mensaje_error)
    """
    if not username:
        return False, "El username es requerido"
    
    if len(username) < 3:
        return False, "El username debe tener al menos 3 caracteres"
    
    if len(username) > 80:
        return False, "El username no puede exceder 80 caracteres"
    
    # Solo permitir letras, números, guiones y guiones bajos
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        return False, "El username solo puede contener letras, números, guiones y guiones bajos"
    
    return True, "Username válido"
