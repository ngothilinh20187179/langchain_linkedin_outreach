import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from backend.agents.linkedin_lookup import lookuplinkedin
from backend.third_parties.tavilycrawl import craw_linkedin_data
from langchain.prompts import PromptTemplate
from output_parsers import summary_parser, Summary

load_dotenv()

def linkedin_outreach(username: str):
    foundusers = lookuplinkedin(username=username)
    crawldata = craw_linkedin_data(linkedin_url=foundusers)
    
    summary_template = """
    given the information about a person from linkedin {information},
    I want you to create:
    1. A short summary
    2. Two interesting facts about them 

    Use information from Linkedin
    \n{format_instructions}
    """
    
    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
        partial_variables={
            "format_instructions": summary_parser.get_format_instructions()
        },
    )
    
    llm = AzureChatOpenAI(
        api_key=os.environ["CHATBOT_AZURE_OPENAI_API_KEY"],
        azure_deployment=os.environ["CHATBOT_AZURE_OPENAI_DEPLOYMENT_NAME"], 
        api_version=os.environ["CHATBOT_AZURE_OPENAI_API_VERSION"],
        model=os.environ["CHATBOT_AZURE_OPENAI_MODEL_NAME"],
        temperature=0,
    )
    
    chain = summary_prompt_template | llm | summary_parser
    
    res = chain.invoke(input={"information": crawldata})

    return res, crawldata.get("linkedin_url")


if __name__ == "__main__":
    linkedin_outreach()
