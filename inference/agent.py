"""DataFrame agent creation and querying using LangChain."""

import pandas as pd
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from langchain_openai import ChatOpenAI


def build_dataframe_agent(
    llm: ChatOpenAI,
    df: pd.DataFrame,
    prefix: str = "",
):
    """
    Create a LangChain agent capable of querying a pandas DataFrame.

    Args:
        llm: The language model instance to use.
        df: The DataFrame the agent will analyze.
        prefix: Optional system prompt prefix for the agent.

    Returns:
        A configured AgentExecutor instance.
    """
    return create_pandas_dataframe_agent(
        llm,
        df,
        verbose=True,
        agent_type="openai-tools",
        prefix=prefix,
        allow_dangerous_code=True,
    )


def query_agent(agent, question: str) -> str:
    """
    Invoke the agent with a natural language question.

    Args:
        agent: The AgentExecutor to query.
        question: The natural language question to ask.

    Returns:
        The agent's response as a string.
    """
    response = agent.invoke(question)
    return response["output"]
