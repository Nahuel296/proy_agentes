import json
from cliente_llm import invocar_llm

def agente_sintetizador(consulta_original: str, analisis_jerga: list) -> dict:
    """
    Usa el LLM para generar una clasificación de sentimiento final y una explicación,
    basándose en la consulta original y el análisis de la jerga.
    """
    print("\n✍️ Agente Sintetizador: Generando el resumen final de sentimiento...")

    system_prompt = """
    Eres un experto en análisis de sentimientos. Tu tarea es generar un resumen final de una reseña de usuario.
    Te proporcionaré la reseña original y un análisis detallado de sus frases, incluyendo la traducción de cualquier jerga.
    Basándote en toda esta información, determina un sentimiento general (Positivo, Negativo, Mixto)
    y escribe una explicación concisa que justifique tu clasificación, mencionando cómo la jerga influyó en la interpretación.
    Devuelve un objeto JSON con las claves "sentimiento_general" y "explicacion".
    """
    
    contexto = json.dumps(analisis_jerga, indent=2, ensure_ascii=False)
    user_prompt = f"""
    Reseña Original: "{consulta_original}"
    
    Análisis de Frases y Jerga:
    {contexto}
    
    Por favor, genera el resumen de sentimiento final en formato JSON.
    """

    respuesta_llm = invocar_llm(system_prompt, user_prompt)
    
    if respuesta_llm:
        try:
            return json.loads(respuesta_llm)
        except json.JSONDecodeError:
            print("💥 Sintetizador: Error al decodificar la respuesta JSON final.")
            return {"sentimiento_general": "Indeterminado", "explicacion": "Error en el procesamiento."}
    return {"sentimiento_general": "Indeterminado", "explicacion": "No se pudo obtener respuesta del LLM."}