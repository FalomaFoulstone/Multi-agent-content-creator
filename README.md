# Multi-Agent Content Creator

A local multi-agent AI application built with Python, CrewAI, and Streamlit. It uses Ollama (Llama 3.2) to power a Researcher and Writer agent that collaborate to automatically generate comprehensive blog posts from a user-provided topic.

## Features
* Local LLM execution via Ollama (Llama 3.2)
* Multi-agent orchestration using CrewAI
* Web-based UI built with Streamlit

## Prerequisites
* Python 3.x
* Ollama installed locally

## Setup Instructions

```powershell
git clone [https://github.com/FalomaFoulstone/Multi-agent-content-creator.git](https://github.com/FalomaFoulstone/Multi-agent-content-creator.git)
cd Multi-agent-content-creator
python -m venv venv
.\venv\Scripts\activate
pip install crewai streamlit langchain-openai
ollama pull llama3.2
