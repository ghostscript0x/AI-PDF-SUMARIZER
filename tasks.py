"""
Task Definitions for PDF Summarization Workflow

This module defines the CrewAI tasks that structure the AI agent workflow:
- Research Task: Extract and analyze key information from PDF content
- Writer Task: Transform research into executive-ready summaries

Tasks are designed to work sequentially, with the writer building on research output.
"""

from crewai import Task
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from crewai import Agent


def create_research_task(researcher, pdf_text: str) -> Task:
    """Create the deep research task for PDF analysis.

    Args:
        researcher: The CrewAI agent responsible for research.
        pdf_text (str): Extracted text content from the PDF.

    Returns:
        Task: Configured research task for CrewAI workflow.
    """
    task1 = Task(
        description=f"Analyze the following PDF content: {pdf_text}. Extract all key facts, metrics, dates, citations, and important insights. Validate accuracy before completing.",
        expected_output="A detailed research report with: 1) Executive findings 2) Key metrics 3) Important quotes 4) Data points and statistics 5) Notable patterns or anomalies",
        agent=researcher,
    )
    return task1


def create_writer_task(writer, context: Task) -> Task:
    """Create the executive summary writing task.

    Args:
        writer: The CrewAI agent responsible for writing.
        context (Task): The research task whose output will be summarized.

    Returns:
        Task: Configured writing task for CrewAI workflow.
    """
    task2 = Task(
        description="Using the research provided, create a professional executive summary suitable for C-level stakeholders. Focus on actionable insights and business impact.",
        expected_output="A polished summary with: 1) Executive Summary (2-3 paragraphs) 2) Key Findings (organized by importance) 3) Critical Metrics 4) Recommendations or Next Steps",
        agent=writer,
        context=[context],
    )
    return task2
