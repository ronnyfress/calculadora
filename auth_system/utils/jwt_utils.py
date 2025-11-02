"""
Utilidades para manejo de JWT
"""
import jwt
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify
from config import Config


def generate_token(user_id, username):
    """
    Genera un token JWT para el usuario
    
    Args:
        user_id (int): ID del usuario
        username (str): Username del usuario
        
    Returns:
        str: Token JWT
    """
    payload = {
        'user_id': user_id,
        'username': username,
        'exp': datetime.utcnow() + Config.get_jwt_expiration(),
        'iat': datetime.utcnow()
    }
    
    token = jwt.encode(
        payload,
        Config.JWT_SECRET_KEY,
        algorithm=Config.JWT_ALGORITHM
    )
    
    return token


def decode_token(token):
    """
    Decodifica y valida un token JWT
    
    Args:
        token (str): Token JWT
        
    Returns:
        dict: Payload del token o None si es inválido
    """
    try:
        payload = jwt.decode(
            token,
            Config.JWT_SECRET_KEY,
            algorithms=[Config.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def token_required(f):
    """
    Decorador para proteger rutas que requieren autenticación
    
    Args:
        f: Función a decorar
        
    Returns:
        function: Función decorada
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Obtener token del header Authorization
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                # Formato esperado: "Bearer <token>"
                token = auth_header.split(' ')[1]
            except IndexError:
                return jsonify({
                    'success': False,
                    'message': 'Formato de token inválido. Use: Bearer <token>'
                }), 401
        
        if not token:
            return jsonify({
                'success': False,
                'message': 'Token de autenticación requerido'
            }), 401
        
        # Decodificar token
        payload = decode_token(token)
        
        if not payload:
            return jsonify({
                'success': False,
                'message': 'Token inválido o expirado'
            }), 401
        
        # Pasar información del usuario a la función
        return f(current_user=payload, *args, **kwargs)
    
    return decorated
