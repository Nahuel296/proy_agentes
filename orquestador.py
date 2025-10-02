from agentes.analista import agente_analista
from agentes.investigador import agente_investigador
from agentes.sintetizador import agente_sintetizador

def orquestador(consulta: str):
    """
    Coordina a los agentes para procesar la consulta del usuario.
    """
    print(f"🚀 Orquestador: Iniciando proceso para la consulta: '{consulta}'\n")

    analisis_frases = agente_analista(consulta)
    if not analisis_frases or not analisis_frases.get("frases"):
        print("🛑 Orquestador: El analista no pudo extraer frases. Terminando proceso.")
        return

    investigacion_jerga = agente_investigador(analisis_frases["frases"])
    if not investigacion_jerga:
        print("🛑 Orquestador: El investigador no pudo analizar las frases. Terminando proceso.")
        return

    resumen_final = agente_sintetizador(consulta, investigacion_jerga)
    
    print("\n" + "="*50)
    print("✅ ANÁLISIS DE SENTIMIENTO COMPLETADO ✅")
    print("="*50)
    print(f"SENTIMIENTO GENERAL: {resumen_final.get('sentimiento_general', 'N/A')}")
    print("\nEXPLICACIÓN:")
    print(resumen_final.get('explicacion', 'N/A'))
    print("="*50)