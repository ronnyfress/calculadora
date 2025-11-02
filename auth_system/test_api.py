"""
Script de prueba para la API de autenticación
Ejecutar: python test_api.py
"""
import requests
import json

BASE_URL = "http://localhost:5000"


def print_response(title, response):
    """Imprime la respuesta de forma formateada"""
    print(f"\n{'='*60}")
    print(f"🔍 {title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))


def test_health_check():
    """Prueba el endpoint de health check"""
    response = requests.get(f"{BASE_URL}/")
    print_response("Health Check", response)
    return response.status_code == 200


def test_register():
    """Prueba el registro de usuario"""
    data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "Test1234!",
        "first_name": "Test",
        "last_name": "User"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    
    print_response("Registro de Usuario", response)
    
    if response.status_code == 201:
        return response.json()['data']['token']
    return None


def test_login():
    """Prueba el login de usuario"""
    data = {
        "login": "test@example.com",
        "password": "Test1234!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    
    print_response("Login de Usuario", response)
    
    if response.status_code == 200:
        return response.json()['data']['token']
    return None


def test_get_profile(token):
    """Prueba obtener el perfil del usuario"""
    response = requests.get(
        f"{BASE_URL}/api/auth/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    print_response("Obtener Perfil", response)
    return response.status_code == 200


def test_update_profile(token):
    """Prueba actualizar el perfil del usuario"""
    data = {
        "first_name": "Test Updated",
        "last_name": "User Updated"
    }
    
    response = requests.put(
        f"{BASE_URL}/api/auth/profile",
        json=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    )
    
    print_response("Actualizar Perfil", response)
    return response.status_code == 200


def test_change_password(token):
    """Prueba cambiar la contraseña"""
    data = {
        "current_password": "Test1234!",
        "new_password": "NewTest1234!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/change-password",
        json=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    )
    
    print_response("Cambiar Contraseña", response)
    return response.status_code == 200


def test_invalid_token():
    """Prueba con token inválido"""
    response = requests.get(
        f"{BASE_URL}/api/auth/profile",
        headers={"Authorization": "Bearer token_invalido"}
    )
    
    print_response("Token Inválido (debe fallar)", response)
    return response.status_code == 401


def main():
    """Ejecuta todas las pruebas"""
    print("\n" + "="*60)
    print("🧪 INICIANDO PRUEBAS DE LA API DE AUTENTICACIÓN")
    print("="*60)
    
    try:
        # 1. Health Check
        print("\n📍 Prueba 1: Health Check")
        if not test_health_check():
            print("❌ Health check falló")
            return
        print("✅ Health check exitoso")
        
        # 2. Registro
        print("\n📍 Prueba 2: Registro de Usuario")
        token = test_register()
        if not token:
            print("❌ Registro falló")
            return
        print("✅ Registro exitoso")
        
        # 3. Login
        print("\n📍 Prueba 3: Login de Usuario")
        token = test_login()
        if not token:
            print("❌ Login falló")
            return
        print("✅ Login exitoso")
        
        # 4. Obtener perfil
        print("\n📍 Prueba 4: Obtener Perfil")
        if not test_get_profile(token):
            print("❌ Obtener perfil falló")
            return
        print("✅ Obtener perfil exitoso")
        
        # 5. Actualizar perfil
        print("\n📍 Prueba 5: Actualizar Perfil")
        if not test_update_profile(token):
            print("❌ Actualizar perfil falló")
            return
        print("✅ Actualizar perfil exitoso")
        
        # 6. Cambiar contraseña
        print("\n📍 Prueba 6: Cambiar Contraseña")
        if not test_change_password(token):
            print("❌ Cambiar contraseña falló")
            return
        print("✅ Cambiar contraseña exitoso")
        
        # 7. Token inválido
        print("\n📍 Prueba 7: Token Inválido")
        if not test_invalid_token():
            print("❌ Validación de token falló")
            return
        print("✅ Validación de token exitosa")
        
        print("\n" + "="*60)
        print("🎉 TODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
        print("="*60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: No se pudo conectar al servidor")
        print("Asegúrate de que el servidor esté corriendo en http://localhost:5000")
        print("Ejecuta: python app.py")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")


if __name__ == "__main__":
    main()
