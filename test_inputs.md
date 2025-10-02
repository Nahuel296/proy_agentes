# Ejemplos de Consultas para Probar el Analizador de Sentimientos con Contexto de Jerga

Utiliza los siguientes ejemplos para probar la robustez y la correcta orquestación de tus agentes. Estos casos requieren que el Analista separe ideas, que el Investigador interprete la jerga, y que el Sintetizador combine toda la información.

## 🧪 Casos de Prueba 

### 1. Sentimiento Mixto con Jerga (Positivo y Negativo)

| Input de Prueba | Enfoque |
| :--- | :--- |
| **"El show estuvo brutal, la banda se la re bancó, pero la gente era un bajón."** | Combina jerga positiva (**brutal**, **se la re bancó**) con jerga negativa (**bajón**). |
| **"Esa comida es una joya, pero el precio es un choreo absoluto."** | Jerga positiva (**joya**) y negativa (**choreo**). El Sintetizador debe justificar el sentimiento mixto. |
| **"La atención del local es un garrón, pero el producto que compré es un golazo."** | Sentimiento Negativo (**garrón**) vs. Positivo (**golazo**). |

### 2. Sentimiento Positivo con Jerga (Requiere Traducción)

| Input de Prueba | Enfoque |
| :--- | :--- |
| **"Mi nuevo auto es un caño, me salió re barato y es un fierro."** | Jerga regional positiva (**caño**, **re barato**, **fierro**). El Investigador debe identificarlas todas. |
| **"El curso estuvo zarpado, el profesor es un capo."** | Jerga de elogio (**zarpado**, **capo**). |
| **"Aguante ese equipo, ayer jugaron con todo y la rompieron."** | Jerga de apoyo (**Aguante**, **la rompieron**). |

### 3. Sentimiento Negativo con Jerga (Requiere Traducción)

| Input de Prueba | Enfoque |
| :--- | :--- |
| **"El partido fue un embole, me re calenté con el árbitro."** | Jerga negativa (**embole**, **me re calenté**). |
| **"¡Qué bajón! Tuve un quilombo con el banco y no me dan bola."** | Jerga que denota problema (**bajón**, **quilombo**) y desatención (**no me dan bola**). |
| **"Ese lugar es un desastre, la comida es un asco y es re choto."** | Jerga de desprecio (**asco**, **re choto**). |

### 4. Casos Desafiantes (Ironía o Subjetividad)

| Input de Prueba | Enfoque |
| :--- | :--- |
| **"Qué suerte la mía, me tocó esperar tres horas para que me atendieran, qué maravilla."** | **Ironía**. El Sintetizador debe notar que el sentimiento real es Negativo. |
| **"Es la mejor película que vi en el mes, es un 10 rotundo. No me gustó el final, igual."** | Contraste muy fuerte. El Analista debe aislar las frases para que el Sintetizador priorice el sentimiento general. |