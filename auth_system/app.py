"""
Aplicación principal Flask - Sistema de Autenticación
"""
import os
from flask import Flask, jsonify
from flask_cors import CORS
from models.user import db
from routes import auth_bp
from config import config


def create_app(config_name='development'):
    """
    Factory para crear la aplicación Flask
    
    Args:
        config_name (str): Nombre de la configuración a usar
        
    Returns:
        Flask: Aplicación Flask configurada
    """
    app = Flask(__name__)
    
    # Cargar configuración
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    CORS(app)
    
    # Registrar blueprints
    app.register_blueprint(auth_bp)
    
    # Crear tablas de base de datos
    with app.app_context():
        db.create_all()
    
    # Ruta de health check
    @app.route('/')
    def index():
        return jsonify({
            'success': True,
            'message': 'API de Autenticación - Sistema funcionando correctamente',
            'version': '1.0.0',
            'endpoints': {
                'register': '/api/auth/register [POST]',
                'login': '/api/auth/login [POST]',
                'profile': '/api/auth/profile [GET, PUT]',
                'change_password': '/api/auth/change-password [POST]'
            }
        }), 200
    
    # Manejador de errores 404
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'message': 'Endpoint no encontrado'
        }), 404
    
    # Manejador de errores 500
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'success': False,
            'message': 'Error interno del servidor'
        }), 500
    
    return app


if __name__ == '__main__':
    # Obtener configuración del entorno
    env = os.getenv('FLASK_ENV', 'development')
    app = create_app(env)
    
    # Configuración del servidor
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    
    print(f"""
    ╔══════════════════════════════════════════════════════════╗
    ║  Sistema de Autenticación Profesional - Python + Flask  ║
    ╚══════════════════════════════════════════════════════════╝
    
    🚀 Servidor iniciado en: http://localhost:{port}
    🔧 Modo: {env}
    📝 Debug: {debug}
    
    Endpoints disponibles:
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📍 GET  /                           - Health check
    📍 POST /api/auth/register          - Registrar usuario
    📍 POST /api/auth/login             - Iniciar sesión
    📍 GET  /api/auth/profile           - Obtener perfil (requiere token)
    📍 PUT  /api/auth/profile           - Actualizar perfil (requiere token)
    📍 POST /api/auth/change-password   - Cambiar contraseña (requiere token)
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    Presiona CTRL+C para detener el servidor
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
