from supabase import create_client, create_client

#1. Credenciales de conexion (Sustituir con las de tu proyecto)
URL = "https://xrfchvznoxpjplykyvhx.supabase.co"
KEY = "sb_publishable_WizzJR7s_RhPXTBqmaSVdg_gROSUWXj"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo= input("Ingresa tu correo electronico: ")
contrasena = input("Crea una contraseña (minimo 6 caracteres): ")

#2 Rregistro y envio automatico de correo de verificacion
try:
    respuesta = supabase.auth.sign_up({
        "email": correo,
        "password": contrasena
    })
    print("Cn¡REGISTRO EXITOSO!")
    print("se a enviado un correo de verificacion a:", correo)
    print("revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrio un error al registrar:", error)
