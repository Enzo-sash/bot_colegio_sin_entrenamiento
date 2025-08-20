def responder(entrada, base_conocimiento):
    for pregunta, respuesta in base_conocimiento.items():
        if pregunta in entrada:
            return respuesta
    return "Lo siento, no tengo una respuesta para eso. ¿Podrías preguntarme algo diferente?"
