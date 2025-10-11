import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain.prompts import PromptTemplate
from langchain import hub
from langchain.agents import (
    create_react_agent,
    AgentExecutor
)
from langchain_core.tools import Tool
from tools.tavily_search import get_profile_url_tavily

load_dotenv()
    
def lookuplinkedin(username: str) -> str:
    llm = AzureChatOpenAI(
        api_key=os.environ["CHATBOT_AZURE_OPENAI_API_KEY"],
        azure_deployment=os.environ["CHATBOT_AZURE_OPENAI_DEPLOYMENT_NAME"], 
        api_version=os.environ["CHATBOT_AZURE_OPENAI_API_VERSION"],
        model=os.environ["CHATBOT_AZURE_OPENAI_MODEL_NAME"],
        temperature=0,
    )
    
    template = """
    I give you a full name of a person {fullname}.
    I want you to use that full name and get a link to their Linkedin project page.
    Your answer should contain only a URL
    """
    prompt_template = PromptTemplate(
        template=template,
        input_variables=["fullname"]
    )
    
    # ReAct Agent
    agent_tool = [
        Tool(
            name="Crawl 4 linkedin profile page",
            func=get_profile_url_tavily,
            description="tool for get the linkedin page url"
        )
    ]
    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(
        llm= llm,
        prompt=react_prompt,
        tools=agent_tool
    )
    agent_executor = AgentExecutor(
        agent=agent,
        tools=agent_tool,
        verbose=True
    )
    # run
    res = agent_executor.invoke(
        input={
            "input": prompt_template.format_prompt(fullname=username)
        }
    )
    return res["output"]
    
if __name__ == "__main__":
    print(lookuplinkedin(name="Linh Ngo"))
    
    
# REACT_PROMPT_HWCHASE17 = """
# Answer the following questions as best you can. You have access to the following tools:

# {tools}

# Use the following format:

# Question: the input question you must answer
# Thought: you should always think about what to do
# Action: the action to take, should be one of [{tool_names}]
# Action Input: the input to the action
# Observation: the result of the action
# ... (this Thought/Action/Action Input/Observation can repeat N times)
# Thought: I now know the final answer
# Final Answer: the final answer to the original input question formatted according to format_instructions: {format_instructions}

# Begin!

# Question: {input}
# Thought:{agent_scratchpad}
# """