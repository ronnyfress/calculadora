"""
Modelo de Usuario
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import bcrypt

db = SQLAlchemy()


class User(db.Model):
    """Modelo de Usuario para autenticación"""
    
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50), nullable=True)
    last_name = db.Column(db.String(50), nullable=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    last_login = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<User {self.username}>'
    
    def set_password(self, password):
        """
        Hashea y establece la contraseña del usuario
        
        Args:
            password (str): Contraseña en texto plano
        """
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt(rounds=12)
        self.password_hash = bcrypt.hashpw(password_bytes, salt).decode('utf-8')
    
    def check_password(self, password):
        """
        Verifica si la contraseña proporcionada es correcta
        
        Args:
            password (str): Contraseña en texto plano
            
        Returns:
            bool: True si la contraseña es correcta, False en caso contrario
        """
        password_bytes = password.encode('utf-8')
        password_hash_bytes = self.password_hash.encode('utf-8')
        return bcrypt.checkpw(password_bytes, password_hash_bytes)
    
    def update_last_login(self):
        """Actualiza la fecha del último login"""
        self.last_login = datetime.utcnow()
        db.session.commit()
    
    def to_dict(self, include_sensitive=False):
        """
        Convierte el usuario a diccionario
        
        Args:
            include_sensitive (bool): Si incluir información sensible
            
        Returns:
            dict: Representación del usuario en diccionario
        """
        user_dict = {
            'id': self.id,
            'email': self.email,
            'username': self.username,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None
        }
        
        if include_sensitive:
            user_dict['password_hash'] = self.password_hash
            
        return user_dict
    
    @staticmethod
    def find_by_email(email):
        """
        Busca un usuario por email
        
        Args:
            email (str): Email del usuario
            
        Returns:
            User: Usuario encontrado o None
        """
        return User.query.filter_by(email=email).first()
    
    @staticmethod
    def find_by_username(username):
        """
        Busca un usuario por username
        
        Args:
            username (str): Username del usuario
            
        Returns:
            User: Usuario encontrado o None
        """
        return User.query.filter_by(username=username).first()
    
    @staticmethod
    def find_by_id(user_id):
        """
        Busca un usuario por ID
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            User: Usuario encontrado o None
        """
        return User.query.get(user_id)
