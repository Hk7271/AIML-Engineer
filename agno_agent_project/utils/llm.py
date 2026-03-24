import os 
from dotenv import load_dotenv

from agno.models.groq import Groq

load_dotenv()

def get_model():
    """
    Returns the Groq model configured for the agent
    """

    api_key = os.getenv("GROQ_API_KEY")

    
    model = Groq(
        id="llama-3.3-70b-versatile",
        api_key=api_key
    )

    return model
    