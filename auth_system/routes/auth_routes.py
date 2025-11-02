"""
Rutas de autenticación
"""
from flask import Blueprint, request, jsonify
from models.user import User, db
from utils import (
    generate_token,
    token_required,
    validate_email,
    validate_password,
    validate_username
)

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Endpoint para registrar un nuevo usuario
    
    Body JSON:
        - email (str): Email del usuario
        - username (str): Username del usuario
        - password (str): Contraseña del usuario
        - first_name (str, opcional): Nombre del usuario
        - last_name (str, opcional): Apellido del usuario
    
    Returns:
        JSON: Respuesta con el usuario creado y token
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'No se proporcionaron datos'
            }), 400
        
        # Obtener datos
        email = data.get('email', '').strip().lower()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        
        # Validar email
        is_valid, message = validate_email(email)
        if not is_valid:
            return jsonify({
                'success': False,
                'message': message
            }), 400
        email = message  # email normalizado
        
        # Validar username
        is_valid, message = validate_username(username)
        if not is_valid:
            return jsonify({
                'success': False,
                'message': message
            }), 400
        
        # Validar password
        is_valid, message = validate_password(password)
        if not is_valid:
            return jsonify({
                'success': False,
                'message': message
            }), 400
        
        # Verificar si el email ya existe
        if User.find_by_email(email):
            return jsonify({
                'success': False,
                'message': 'El email ya está registrado'
            }), 409
        
        # Verificar si el username ya existe
        if User.find_by_username(username):
            return jsonify({
                'success': False,
                'message': 'El username ya está en uso'
            }), 409
        
        # Crear nuevo usuario
        new_user = User(
            email=email,
            username=username,
            first_name=first_name if first_name else None,
            last_name=last_name if last_name else None
        )
        new_user.set_password(password)
        
        # Guardar en base de datos
        db.session.add(new_user)
        db.session.commit()
        
        # Generar token
        token = generate_token(new_user.id, new_user.username)
        
        return jsonify({
            'success': True,
            'message': 'Usuario registrado exitosamente',
            'data': {
                'user': new_user.to_dict(),
                'token': token
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error al registrar usuario: {str(e)}'
        }), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Endpoint para iniciar sesión
    
    Body JSON:
        - login (str): Email o username del usuario
        - password (str): Contraseña del usuario
    
    Returns:
        JSON: Respuesta con el usuario y token
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'No se proporcionaron datos'
            }), 400
        
        login = data.get('login', '').strip()
        password = data.get('password', '')
        
        if not login or not password:
            return jsonify({
                'success': False,
                'message': 'Login y contraseña son requeridos'
            }), 400
        
        # Buscar usuario por email o username
        user = User.find_by_email(login.lower())
        if not user:
            user = User.find_by_username(login)
        
        if not user:
            return jsonify({
                'success': False,
                'message': 'Credenciales inválidas'
            }), 401
        
        # Verificar contraseña
        if not user.check_password(password):
            return jsonify({
                'success': False,
                'message': 'Credenciales inválidas'
            }), 401
        
        # Verificar si el usuario está activo
        if not user.is_active:
            return jsonify({
                'success': False,
                'message': 'Usuario inactivo. Contacte al administrador'
            }), 403
        
        # Actualizar último login
        user.update_last_login()
        
        # Generar token
        token = generate_token(user.id, user.username)
        
        return jsonify({
            'success': True,
            'message': 'Login exitoso',
            'data': {
                'user': user.to_dict(),
                'token': token
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error al iniciar sesión: {str(e)}'
        }), 500


@auth_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(current_user):
    """
    Endpoint para obtener el perfil del usuario autenticado
    
    Headers:
        - Authorization: Bearer <token>
    
    Returns:
        JSON: Datos del usuario
    """
    try:
        user = User.find_by_id(current_user['user_id'])
        
        if not user:
            return jsonify({
                'success': False,
                'message': 'Usuario no encontrado'
            }), 404
        
        return jsonify({
            'success': True,
            'data': {
                'user': user.to_dict()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error al obtener perfil: {str(e)}'
        }), 500


@auth_bp.route('/profile', methods=['PUT'])
@token_required
def update_profile(current_user):
    """
    Endpoint para actualizar el perfil del usuario autenticado
    
    Headers:
        - Authorization: Bearer <token>
    
    Body JSON:
        - first_name (str, opcional): Nombre del usuario
        - last_name (str, opcional): Apellido del usuario
        - email (str, opcional): Nuevo email
    
    Returns:
        JSON: Usuario actualizado
    """
    try:
        user = User.find_by_id(current_user['user_id'])
        
        if not user:
            return jsonify({
                'success': False,
                'message': 'Usuario no encontrado'
            }), 404
        
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'No se proporcionaron datos'
            }), 400
        
        # Actualizar campos
        if 'first_name' in data:
            user.first_name = data['first_name'].strip()
        
        if 'last_name' in data:
            user.last_name = data['last_name'].strip()
        
        if 'email' in data:
            new_email = data['email'].strip().lower()
            is_valid, message = validate_email(new_email)
            if not is_valid:
                return jsonify({
                    'success': False,
                    'message': message
                }), 400
            
            # Verificar si el email ya existe
            existing_user = User.find_by_email(message)
            if existing_user and existing_user.id != user.id:
                return jsonify({
                    'success': False,
                    'message': 'El email ya está en uso'
                }), 409
            
            user.email = message
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Perfil actualizado exitosamente',
            'data': {
                'user': user.to_dict()
            }
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error al actualizar perfil: {str(e)}'
        }), 500


@auth_bp.route('/change-password', methods=['POST'])
@token_required
def change_password(current_user):
    """
    Endpoint para cambiar la contraseña del usuario autenticado
    
    Headers:
        - Authorization: Bearer <token>
    
    Body JSON:
        - current_password (str): Contraseña actual
        - new_password (str): Nueva contraseña
    
    Returns:
        JSON: Confirmación del cambio
    """
    try:
        user = User.find_by_id(current_user['user_id'])
        
        if not user:
            return jsonify({
                'success': False,
                'message': 'Usuario no encontrado'
            }), 404
        
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'No se proporcionaron datos'
            }), 400
        
        current_password = data.get('current_password', '')
        new_password = data.get('new_password', '')
        
        if not current_password or not new_password:
            return jsonify({
                'success': False,
                'message': 'Contraseña actual y nueva contraseña son requeridas'
            }), 400
        
        # Verificar contraseña actual
        if not user.check_password(current_password):
            return jsonify({
                'success': False,
                'message': 'Contraseña actual incorrecta'
            }), 401
        
        # Validar nueva contraseña
        is_valid, message = validate_password(new_password)
        if not is_valid:
            return jsonify({
                'success': False,
                'message': message
            }), 400
        
        # Actualizar contraseña
        user.set_password(new_password)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Contraseña actualizada exitosamente'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error al cambiar contraseña: {str(e)}'
        }), 500
