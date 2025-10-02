from orquestador import orquestador

def iniciar_analizador_de_sentimientos():
    """
    Inicia la aplicación de análisis de sentimientos,
    permitiendo al usuario ingresar reseñas en un bucle.
    """
    print("--- 🤖 Analizador de Sentimientos con Contexto de Jerga 🤖 ---")
    print("Escribe una reseña o comentario (ej. 'la peli estuvo zarpada pero el lugar era un bajón').")
    print("Escribe 'salir' para terminar.")

    while True:
        consulta = input("\nIngresa tu reseña > ")

        if consulta.lower() == 'salir':
            print("\n¡Hasta la próxima! 👋")
            break
        
        if not consulta:
            print("Por favor, introduce un texto para analizar.")
            continue
            
        orquestador(consulta)

if __name__ == "__main__":
    iniciar_analizador_de_sentimientos()