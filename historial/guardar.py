import os

def guardar_conversacion(usuario, bot):
    os.makedirs("historial", exist_ok=True)
    with open("historial/conversaciones.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"👦 Tú: {usuario}\n")
        archivo.write(f"🤖 BotColeg: {bot}\n\n")
