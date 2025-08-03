from langchain.agents import initialize_agent
from langchain.agents import AgentType
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchResults
from langchain.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatMessagePromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
import os 
from dotenv import load_dotenv 

load_dotenv()


#3 tools: greet, get weather, search

class greetInput(BaseModel):
    name: str

def greetUser(name:str) -> str:
    return f"Hello {name}! Have a great day!"

greet_tool = Tool(
    name="greetuser",
    func=greetUser,
    description="Greets a user with their name",
    args_schema=greetInput
)



class weather(BaseModel):
    location:str

def getWeather(location:str) -> str:
    return f"weather for your city {location} is balmy."

weather_tool = Tool(
    name="getWeather",
    func=getWeather,
    description="Get weather of the city",
    args_schema=weather
)


search = DuckDuckGoSearchRun(name="search")


tools = [greet_tool,weather_tool,search]

llm = ChatGroq(
    api_key = os.getenv("api_key"),
    model="llama3-8b-8192"    
)


agent = initialize_agent(
    tools = tools,
    llm = llm,
    agent= AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose = True

)

response = agent.run("how to lit a bonfire without a lighter")
print(response)












print("\033[92mSuccess\033[0m")
