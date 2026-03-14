from dotenv import load_dotenv
from schema import QueryRequest, ResearchResponse
from fastapi import FastAPI

from langchain_groq import ChatGroq
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent

load_dotenv()

app = FastAPI(title="Research Agent")


llm = ChatGroq(model="llama-3.3-70b-versatile")

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=f"""
You are a research assistant.

Always return the answer strictly in this format:
{parser.get_format_instructions()}
"""
)


@app.post("/research", response_model=ResearchResponse)
def research(data: QueryRequest):

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": data.query}
            ]
        }
    )
    output_text = response["messages"][-1].content
    parsed_output = parser.parse(output_text)
    return parsed_output