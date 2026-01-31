from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from system_promts import NEWS_AGENT_PROMT, ROUTER_AGENT_SYSTEM_PROMT, SCAM_PROMT
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini-2025-04-14")


def router_agent(state):
    promt = ChatPromptTemplate.from_messages([
        ("system", ROUTER_AGENT_SYSTEM_PROMT),
        ("human", "{input}")
    ])

    routing_chain = promt | llm
    agent_category = routing_chain.invoke({"input": state["input"]})

    return {"route": agent_category.content}


def scam_agent(state):
    promt = ChatPromptTemplate.from_messages([
        ("system", SCAM_PROMT),
        ("human", "{input}")
    ])

    routing_chain = promt | llm
    scam = routing_chain.invoke({"input": state["input"]})

    return {"route": scam}


def news_agent(state):
    web_search_tool = TavilySearch(max_results=5)

    agent = create_agent(
        model=llm,
        system_prompt=NEWS_AGENT_PROMT,
        tools=[web_search_tool]
    )

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": state["input"]}
        ]
    })

    # Return 'response' key, not 'reason'
    return {"response": result["messages"][-1].content}
