from config import MENSAJE_BIENVENIDA, MENSAJE_SALIDA

def mostrar_bienvenida():
    print("=" * 50)
    print(MENSAJE_BIENVENIDA)
    print("=" * 50)

def despedida():
    print("\n" + MENSAJE_SALIDA)
