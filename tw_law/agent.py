import os
import google.generativeai as genai
from google.generativeai.types import FunctionDeclaration, Tool

# Define tools for the model
# We will use the functions directly as tools for Gemini 2.0 Flash
from .tools import list_supported_laws, get_law_content

# Configure the model
# Note: In a real ADK setup, we might use a specific ADK wrapper class.
# But for simplicity and standard GenAI usage that is compatible with ADK web:

class SimpleAgent:
    def __init__(self, model_name="gemini-2.0-flash-exp"):
        self.model_name = model_name
        # The API key is expected to be in GOOGLE_API_KEY env var
        if "GOOGLE_API_KEY" not in os.environ:
             print("Warning: GOOGLE_API_KEY not found in environment variables.")

        self.tools = [list_supported_laws, get_law_content]
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            tools=self.tools,
            system_instruction="你是一個專業的台灣法律助手。請使用繁體中文回答。當用戶詢問法律問題時，請優先查閱相關法律條文。"
        )

    def generate_response(self, prompt):
        # This is a synchronous wrapper for the chat
        chat = self.model.start_chat(enable_automatic_function_calling=True)
        response = chat.send_message(prompt)
        return response.text

# Initialize the agent instance
# The ADK Web UI expects an object named 'agent'
agent = SimpleAgent()
