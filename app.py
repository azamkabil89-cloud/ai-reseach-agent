import os

import streamlit as st
from crewai import Agent, Crew, LLM, Task
from crewai.tools import tool
from ddgs import DDGS


@tool("DuckDuckGo Search")
def search_web(query: str) -> str:
    """Search DuckDuckGo and return titles, URLs, and result summaries."""
    try:
        results = DDGS().text(query, max_results=8)
        if not results:
            return "No search results found."

        lines = []
        for i, item in enumerate(results, start=1):
            lines.append(
                f"{i}. {item.get('title', 'No title')}\n"
                f"URL: {item.get('href', 'No URL')}\n"
                f"Summary: {item.get('body', 'No summary')}"
            )
        return "\n\n".join(lines)
    except Exception as exc:
        return f"Search failed: {exc}"


def generate_report(topic: str, api_key: str) -> str:
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.2,
    )

    researcher = Agent(
        role="AI Research Analyst",
        goal="Research the requested topic and produce an accurate, well-structured report.",
        backstory=(
            "You are a careful research analyst. You search the web, compare "
            "available information, distinguish facts from uncertainty, and "
            "include source URLs. You never invent sources or statistics."
        ),
        tools=[search_web],
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=8,
    )
import os

import streamlit as st
from crewai import Agent, Crew, LLM, Task
from crewai.tools import tool
from ddgs import DDGS


@tool("DuckDuckGo Search")
def search_web(query: str) -> str:
    """Search DuckDuckGo and return titles, URLs, and result summaries."""
    try:
        results = DDGS().text(query, max_results=8)
        if not results:
            return "No search results found."

        lines = []
        for i, item in enumerate(results, start=1):
            lines.append(
                f"{i}. {item.get('title', 'No title')}\n"
                f"URL: {item.get('href', 'No URL')}\n"
                f"Summary: {item.get('body', 'No summary')}"
            )
        return "\n\n".join(lines)
    except Exception as exc:
        return f"Search failed: {exc}"


def generate_report(topic: str, api_key: str) -> str:
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.2,
    )

    researcher = Agent(
        role="AI Research Analyst",
        goal="Research the requested topic and produce an accurate, well-structured report.",
        backstory=(
            "You are a careful research analyst. You search the web, compare "
            "available information, distinguish facts from uncertainty, and "
            "include source URLs. You never invent sources or statistics."
        ),
        tools=[search_web],
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=8,
    )
