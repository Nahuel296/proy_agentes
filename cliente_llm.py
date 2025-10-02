import os
import openai
from dotenv import load_dotenv

load_dotenv()

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODELO_LLM = "gpt-4o-mini-2024-07-18"

def invocar_llm(system_prompt: str, user_prompt: str, formato_json: bool = True) -> str:
    """
    Función centralizada para hacer llamadas al LLM.
    """
    print(f"🤖 Invocando al LLM con el modelo: {MODELO_LLM}...")
    try:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        response_format = {"type": "json_object"} if formato_json else {"type": "text"}
        
        response = client.chat.completions.create(
            model=MODELO_LLM,
            messages=messages,
            temperature=0.1,
            response_format=response_format
        )
        contenido = response.choices[0].message.content
        print("✅ Respuesta del LLM recibida.")
        return contenido
    except Exception as e:
        print(f"💥 Error al invocar el LLM: {e}")
        return None