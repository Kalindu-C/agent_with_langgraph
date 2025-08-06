import os
from dotenv import load_dotenv
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field

from utils.config_loader import load_config

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

load_dotenv()  # Load environment variables from .env file

# configuration wrote in yml file going to load in here
class ConfigLoader:
    def __init__(self):
        print(f"Loaded config.....")
        self.config = load_config()  ## yam loader
    
    def __getitem__(self, key):
        return self.config[key] # enable to get any key spesific data


# initialize and return the model
class ModelLoader(BaseModel):
    model_provider: Literal["groq", "openai"] = "groq"
    config: Optional[ConfigLoader] = Field(default=None, exclude=True)

    def model_post_init(self, __context: Any) -> None:
        self.config = ConfigLoader()
    
    class Config:
        arbitrary_types_allowed = True
    
    def load_llm(self):
        """
        Load and return the LLM model.
        """
        print("LLM loading...")
        print(f"Loading model from provider: {self.model_provider}")

        if self.config is None:
            self.config = ConfigLoader()
        
        if self.model_provider == "groq":
            print("Loading LLM from Groq..............")
            groq_api_key = os.getenv("GROQ_API_KEY")
            model_name = self.config["llm"]["groq"]["model_name"]
            print(f"Using model: {model_name}")
            from pydantic import SecretStr
            llm = ChatGroq(model=model_name, api_key=SecretStr(groq_api_key) if groq_api_key is not None else None)
            
        elif self.model_provider == "openai":
            print("Loading LLM from OpenAI..............")
            openai_api_key = os.getenv("OPENAI_API_KEY")
            print(f"Using OpenAI API Key: {openai_api_key}")
            model_name = self.config["llm"]["openai"]["model_name"]
            from pydantic import SecretStr
            llm = ChatOpenAI(model=model_name, api_key=SecretStr(openai_api_key) if openai_api_key is not None else None)
        
        return llm

