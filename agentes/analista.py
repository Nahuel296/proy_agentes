import json
from cliente_llm import invocar_llm

def agente_analista(consulta: str) -> dict:
    """
    Usa el LLM para analizar la consulta y dividirla en frases clave con sentimiento.
    """
    print("🧠 Agente Analista: Identificando frases clave en la consulta...")

    system_prompt = """
    Eres un experto en análisis de texto. Tu tarea es dividir la siguiente reseña de usuario en frases
    atómicas que contengan una opinión o sentimiento. Ignora frases neutrales.
    Devuelve el resultado en un formato JSON con una única clave "frases".
    Ejemplo: "La peli fue genial pero el asiento era incómodo." -> {"frases": ["La peli fue genial", "el asiento era incómodo"]}
    """
    user_prompt = f"Analiza la siguiente reseña: \"{consulta}\""

    respuesta_llm = invocar_llm(system_prompt, user_prompt)
    
    if respuesta_llm:
        try:
            return json.loads(respuesta_llm)
        except json.JSONDecodeError:
            print("💥 Analista: Error al decodificar la respuesta JSON del LLM.")
            return {"frases": []}
    return {"frases": []}