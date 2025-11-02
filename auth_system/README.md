# 🔐 Sistema de Autenticación Profesional - Python + Flask

Sistema de autenticación completo y profesional desarrollado con Flask, SQLAlchemy, JWT y bcrypt. Incluye registro de usuarios, login, gestión de perfiles y cambio de contraseñas con las mejores prácticas de seguridad.

## 🚀 Características

- ✅ **Registro de usuarios** con validación completa
- ✅ **Login seguro** con JWT tokens
- ✅ **Hash de contraseñas** con bcrypt
- ✅ **Validación de datos** (email, username, password)
- ✅ **Rutas protegidas** con middleware JWT
- ✅ **Gestión de perfiles** (consulta y actualización)
- ✅ **Cambio de contraseña** seguro
- ✅ **Base de datos SQLite** con SQLAlchemy ORM
- ✅ **Arquitectura modular** y escalable
- ✅ **Manejo de errores** profesional
- ✅ **CORS habilitado** para frontend

## 📋 Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## 🔧 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd auth_system
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# En Linux/Mac:
source venv/bin/activate

# En Windows:
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Copiar el archivo de ejemplo y configurar:

```bash
cp .env.example .env
```

Editar `.env` con tus valores:

```env
SECRET_KEY=tu-clave-secreta-super-segura
JWT_SECRET_KEY=tu-jwt-secret-key-super-segura
DATABASE_URI=sqlite:///users.db
JWT_EXPIRATION_HOURS=24
```

## 🎯 Uso

### Iniciar el servidor

```bash
python app.py
```

El servidor estará disponible en: `http://localhost:5000`

## 📡 API Endpoints

### 1. Health Check

```bash
GET /
```

**Respuesta:**
```json
{
  "success": true,
  "message": "API de Autenticación - Sistema funcionando correctamente",
  "version": "1.0.0"
}
```

### 2. Registrar Usuario

```bash
POST /api/auth/register
Content-Type: application/json

{
  "email": "usuario@example.com",
  "username": "usuario123",
  "password": "Password123!",
  "first_name": "Juan",
  "last_name": "Pérez"
}
```

**Respuesta exitosa (201):**
```json
{
  "success": true,
  "message": "Usuario registrado exitosamente",
  "data": {
    "user": {
      "id": 1,
      "email": "usuario@example.com",
      "username": "usuario123",
      "first_name": "Juan",
      "last_name": "Pérez",
      "is_active": true,
      "created_at": "2025-11-02T10:30:00",
      "last_login": null
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

### 3. Iniciar Sesión

```bash
POST /api/auth/login
Content-Type: application/json

{
  "login": "usuario@example.com",
  "password": "Password123!"
}
```

**Nota:** El campo `login` acepta email o username.

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Login exitoso",
  "data": {
    "user": {
      "id": 1,
      "email": "usuario@example.com",
      "username": "usuario123",
      "first_name": "Juan",
      "last_name": "Pérez",
      "is_active": true,
      "last_login": "2025-11-02T10:35:00"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

### 4. Obtener Perfil (Requiere autenticación)

```bash
GET /api/auth/profile
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": 1,
      "email": "usuario@example.com",
      "username": "usuario123",
      "first_name": "Juan",
      "last_name": "Pérez",
      "is_active": true,
      "created_at": "2025-11-02T10:30:00",
      "last_login": "2025-11-02T10:35:00"
    }
  }
}
```

### 5. Actualizar Perfil (Requiere autenticación)

```bash
PUT /api/auth/profile
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "first_name": "Juan Carlos",
  "last_name": "Pérez García",
  "email": "nuevo@example.com"
}
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Perfil actualizado exitosamente",
  "data": {
    "user": {
      "id": 1,
      "email": "nuevo@example.com",
      "username": "usuario123",
      "first_name": "Juan Carlos",
      "last_name": "Pérez García"
    }
  }
}
```

### 6. Cambiar Contraseña (Requiere autenticación)

```bash
POST /api/auth/change-password
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "current_password": "Password123!",
  "new_password": "NewPassword456!"
}
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Contraseña actualizada exitosamente"
}
```

## 🔒 Validaciones de Seguridad

### Contraseña

La contraseña debe cumplir con:
- ✅ Mínimo 8 caracteres
- ✅ Al menos una letra mayúscula
- ✅ Al menos una letra minúscula
- ✅ Al menos un número
- ✅ Al menos un carácter especial (!@#$%^&*(),.?":{}|<>)

### Username

- ✅ Mínimo 3 caracteres
- ✅ Máximo 80 caracteres
- ✅ Solo letras, números, guiones y guiones bajos

### Email

- ✅ Formato válido de email
- ✅ Normalización automática

## 🧪 Ejemplos con cURL

### Registrar usuario

```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "Test1234!",
    "first_name": "Test",
    "last_name": "User"
  }'
```

### Login

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "login": "test@example.com",
    "password": "Test1234!"
  }'
```

### Obtener perfil

```bash
curl -X GET http://localhost:5000/api/auth/profile \
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

## 📁 Estructura del Proyecto

```
auth_system/
├── app.py                  # Aplicación principal Flask
├── config.py              # Configuración de la aplicación
├── requirements.txt       # Dependencias del proyecto
├── .env.example          # Ejemplo de variables de entorno
├── .gitignore            # Archivos ignorados por git
├── README.md             # Documentación
├── models/
│   ├── __init__.py
│   └── user.py           # Modelo de Usuario
├── routes/
│   ├── __init__.py
│   └── auth_routes.py    # Rutas de autenticación
└── utils/
    ├── __init__.py
    ├── jwt_utils.py      # Utilidades JWT
    └── validators.py     # Validadores de datos
```

## 🛡️ Seguridad

- **Bcrypt**: Hash de contraseñas con salt automático
- **JWT**: Tokens seguros con expiración configurable
- **Validación**: Validación estricta de todos los inputs
- **HTTPS**: Recomendado para producción
- **Variables de entorno**: Configuración sensible fuera del código

## 🚀 Despliegue en Producción

### Recomendaciones:

1. **Usar HTTPS**: Siempre usar SSL/TLS en producción
2. **Variables de entorno**: Configurar claves secretas fuertes
3. **Base de datos**: Migrar a PostgreSQL o MySQL
4. **Servidor WSGI**: Usar Gunicorn o uWSGI
5. **Reverse Proxy**: Nginx o Apache
6. **Logging**: Configurar logs apropiados
7. **Rate Limiting**: Implementar límites de peticiones

### Ejemplo con Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

Sistema desarrollado con las mejores prácticas de seguridad y arquitectura profesional.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request para sugerencias o mejoras.

---

**¡Disfruta de tu sistema de autenticación profesional!** 🎉
