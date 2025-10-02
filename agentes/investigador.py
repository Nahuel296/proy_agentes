import json
from cliente_llm import invocar_llm

def agente_investigador(frases: list) -> list:
    """
    Para cada frase, usa el LLM para identificar y 'traducir' jerga o modismos regionales.
    """
    print("\n🔍 Agente Investigador: Buscando jerga y modismos en las frases...")
    resultados_investigacion = []

    system_prompt = """
    Eres un experto en lingüística y jerga regional, especialmente del español rioplatense (Argentina/Uruguay).
    Analiza la frase proporcionada. Si encuentras un término o modismo regional, explícalo.
    Devuelve un objeto JSON con las claves: "frase_original", "contiene_jerga" (booleano),
    "termino_jerga" (el término encontrado o null), "significado" (la explicación o null),
    y "frase_estandar" (la frase con la jerga reemplazada por un lenguaje neutro).
    Si no hay jerga, "contiene_jerga" debe ser false y el resto de los campos relacionados, null.
    """

    for frase in frases:
        user_prompt = f"Analiza la siguiente frase: \"{frase}\""
        respuesta_llm = invocar_llm(system_prompt, user_prompt)
        
        if respuesta_llm:
            try:
                resultados_investigacion.append(json.loads(respuesta_llm))
            except json.JSONDecodeError:
                print(f"💥 Investigador: Error al decodificar JSON para la frase: '{frase}'")

    print(f"📊 Investigación completada: {json.dumps(resultados_investigacion, indent=2, ensure_ascii=False)}")
    return resultados_investigacion