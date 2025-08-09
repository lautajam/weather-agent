from langchain.agents import initialize_agent, Tool
from langchain.prompts import MessagesPlaceholder
import os

from tools.tool_weather import get_weather
from model_local.langchain_qwen_llm import QwenLocalLLM

# Definición de la herramienta clima
weather_tool = Tool(
    name="ConsultaClima",
    func=get_weather,
    description="Usa esta herramienta para conocer el clima actual en una ciudad."
)

# Inicialización del modelo local Qwen
llm = QwenLocalLLM()

# Inicializar agente con el modelo local
weather_agent = initialize_agent(
    tools=[weather_tool],
    llm=llm,
    agent="chat-conversational-react-description",
    verbose=True
)
