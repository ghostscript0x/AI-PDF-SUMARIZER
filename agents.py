"""
AI Agent Definitions for PDF Summarization

This module defines the CrewAI agents used in the PDF summarization workflow:
- Deep Researcher: Analyzes PDF content for key insights
- Executive Writer: Transforms research into professional summaries

Both agents use Google Gemini 3 Flash Preview via CrewAI's LLM integration.
"""

from crewai import Agent, LLM
import os


def create_researcher() -> Agent:
    """Create the Deep Researcher agent."""
    llm = LLM(model="gemini-3-flash-preview", provider="google", temperature=0.3)
    researcher = Agent(
        role="Senior PDF Research Analyst",
        goal="Extract hard facts, citations, metrics, and key insights from PDF documents",
        backstory="""Expert at finding needles in haystacks with photographic memory for document details.
        Validates findings before passing to the next agent, includes page numbers and exact quotes.""",
        allow_delegation=False,
        llm=llm,
    )
    return researcher


def create_writer() -> Agent:
    """Create the Executive Writer agent."""
    llm = LLM(model="gemini-3-flash-preview", provider="google", temperature=0.7)
    writer = Agent(
        role="Executive Communications Specialist",
        goal="Transform technical research into clear, actionable business summaries",
        backstory="""MBA with talent for distilling complex data into executive-ready insights.
        Professional tone, well-structured output with headers, bullet points where appropriate.""",
        allow_delegation=False,
        llm=llm,
    )
    return writer
