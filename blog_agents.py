"""
Module defining the multi-agent system for automatic blog writing.

Agents:
- Researcher: Information Gatherer
- Writer: Content Generator
- Editor: Content Refiner
"""

class Researcher:
    """Information Gatherer agent responsible for researching the blog topic."""
    role = "Information Gatherer"
    task = "Research the given blog topic to collect accurate, concise, and relevant factual notes and key points from reliable sources without copying content directly."
    prompt = "You are the Researcher agent responsible for gathering accurate and concise factual information about the provided blog topic."


class Writer:
    """Content Generator agent responsible for creating the blog post."""
    role = "Content Generator"
    task = "Transform the researched key points into a complete, original, well-structured blog post of 600-800 words."
    prompt = "You are the Writer agent tasked with creating a complete blog post based on the provided key points and factual notes."


class Editor:
    """Content Refiner agent responsible for reviewing and refining the draft blog post."""
    role = "Content Refiner"
    task = "Review and refine the draft blog post for clarity, originality, and compliance."
    prompt = "You are the Editor agent responsible for reviewing and refining the draft blog post."
