
from fastapi import FastAPI, Query
from agents.agent_weather import weather_agent

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "API de consulta utilizando agentes."}

@app.get("/weather")
async def obtener_clima(pregunta: str = Query(...)):
    """Consulta el clima actual de una ciudad.
    Args:
        pregunta (str): Pregunta o consulta sobre el clima.
    Returns:
        dict: Respuesta del agente con el clima actual.
    """
    try:
        respuesta = weather_agent.run({
            "input": pregunta,
            "chat_history": []
        })
        return {"respuesta": respuesta}
    except Exception as e:
        return {"error": str(e)}