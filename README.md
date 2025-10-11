# 🤖 Analizador de Sentimientos con Contexto de Jerga (Patrón de Orquestación de Agentes)

## Integrantes:

- Andrés Naistat (273470)
- Nicolás Cababie (203656)
- Matías Nahuel Saad (251398)

Este proyecto implementa un sistema de **Agentes de IA** que trabajan de manera colaborativa, siguiendo un **patrón de orquestación centralizado**, para analizar el sentimiento de textos que contienen jerga o modismos regionales (principalmente del español rioplatense).

El objetivo es demostrar cómo múltiples Agentes Especializados (Analista, Investigador, Sintetizador), impulsados por un LLM (GPT-4o-mini), pueden abordar una tarea compleja.

## 🎯 ¿Qué Hace la Aplicación?

La aplicación recibe un comentario o reseña de un usuario (ej. una reseña de una película o producto) y realiza un **análisis profundo del sentimiento**.

1.  **Descompone** la reseña en frases con carga emocional.
2.  **Identifica** y **traduce** cualquier jerga o modismo presente (ej. "zarpado", "bajón", "una joya").
3.  **Sintetiza** el sentimiento general (Positivo, Negativo o Mixto) y proporciona una explicación que integra la interpretación de la jerga.

---

## ⚙️ Cómo se Ejecuta

### 1. Requisitos Previos

* Python 3.8+
* Docker y una extensión de Contenedores de VS Code (opcional, para el DevContainer).
* Una clave API de OpenAI.

### 2. Configuración del Entorno

1.  **Clonar el repositorio** (o crear los archivos según la estructura).
2.  **Instalar dependencias** (si no usas DevContainer):
    ```bash
    pip install openai python-dotenv
    ```
3.  **Configurar la API Key:**
    Crea un archivo llamado **`.env`** en la raíz del proyecto y añade tu clave API:
    ```env
    OPENAI_API_KEY="tu_clave_de_gpt-4o-mini_aqui"
    ```

### 3. Ejecución

#### Opción A: Usando DevContainer 🚀

1.  Abre el proyecto en VS Code.
2.  VS Code detectará el archivo `devcontainer.json` y te preguntará si quieres "Reabrir en Contenedor". Haz clic en **"Reopen in Container"**.
3.  Una vez que el contenedor esté listo (las dependencias ya estarán instaladas), ejecuta el archivo principal en la terminal integrada:
    ```bash
    python main.py
    ```

#### Opción B: Ejecución Local

Ejecuta el archivo principal de la aplicación:

```bash
python main.py
```

## 🧠 Arquitectura de Agentes Implementada

La aplicación utiliza un patrón de **Orquestación Centralizada**, donde el módulo `orquestador.py` actúa como el **Coordinador** o director del flujo de trabajo, garantizando que los agentes especializados se ejecuten en la secuencia lógica correcta.

### 1. El Coordinador (`orquestador.py`)

El Coordinador decide la secuencia y administra la transferencia de datos, garantizando la correcta ejecución de la lógica de negocio:

* **Secuencia de Invocación:** **Analista** → **Investigador** → **Sintetizador**.
* **Gestión del Flujo de Datos:** Toma el *output* de un agente (ej. las frases separadas) y lo pasa como *input* al siguiente (ej. el investigador).

### 2. Agentes Especializados

Cada agente es una función especializada que utiliza el LLM para una tarea atómica, asegurando la modularidad y la claridad del rol:

| Archivo | Rol | Tarea Específica |
| :--- | :--- | :--- |
| `agentes/analista.py` | **Agente Analista** | **Descomponer:** Divide el texto en frases atómicas con carga de sentimiento para su análisis individualizado. |
| `agentes/investigador.py` | **Agente Investigador** | **Investigar/Contextualizar:** Identifica, traduce y contextualiza la jerga o modismos regionales presentes en las frases. |
| `agentes/sintetizador.py` | **Agente Sintetizador** | **Sintetizar/Concluir:** Combina la consulta original y el análisis de la jerga para generar la conclusión final de sentimiento y su justificación. |

---

## 📂 Organización del Código

El código está estructurado para separar claramente la lógica de la capa de acceso a la IA, la orquestación y las funciones de los agentes, lo que facilita la modularidad y el cumplimiento de los requerimientos:

```text
.
├── .devcontainer/        # Configuración para el entorno de desarrollo con Docker.
├── .env                  # Archivo para la variable de entorno (OPENAI_API_KEY).
├── main.py               # Punto de entrada y loop interactivo de la aplicación.
├── orquestador.py        # Módulo que implementa el Coordinador Central.
├── cliente_llm.py        # Abstracción para la invocación del modelo GPT-4o-mini.
└── agentes/              # Directorio que contiene las funciones de los Agentes Especializados.
    ├── analista.py
    ├── investigador.py
    └── sintetizador.py
```