from init import mostrar_bienvenida, despedida
from entrenamiento.cargar_datos import cargar_datos
from respuestas.logica_respuesta import responder
from utils.limpieza_texto import limpiar_texto
from historial.guardar import guardar_conversacion

def main():
    mostrar_bienvenida()
    base_conocimiento = cargar_datos()

    while True:
        entrada = input("\n👦 Tú: ").strip()
        entrada_limpia = limpiar_texto(entrada)

        if entrada_limpia in ["salir", "adios", "chao"]:
            despedida()
            break

        respuesta = responder(entrada_limpia, base_conocimiento)
        print(f"🤖 Bot: {respuesta}")

        guardar_conversacion(entrada, respuesta)

if __name__ == "__main__":
    main()
