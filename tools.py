"""
Tool Configuration for PDF Processing

This module provides utility functions for setting up CrewAI tools
used in the PDF summarization workflow. Currently configured for
semantic search capabilities within PDF documents.
"""

from crewai_tools import PDFSearchTool


def get_pdf_tool(pdf_path: str) -> PDFSearchTool:
    """Create a PDFSearchTool for semantic search within PDFs.

    Note: This function is currently not used in the main workflow
    as we extract text directly for better compatibility.

    Args:
        pdf_path (str): Path to the PDF file.

    Returns:
        PDFSearchTool: Configured tool for PDF search operations.
    """
    return PDFSearchTool(pdf=pdf_path)
