import os
from crewai import Agent, Task, Crew, Process, LLM

# CrewAI requires this environment variable to exist, even if we don't use OpenAI.
# Setting it to "NA" prevents a validation error.
os.environ["OPENAI_API_KEY"] = "NA"

# 1. Define the Local Model
# This points CrewAI to the Ollama server running on your machine
local_llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

def run_agent_team(topic):
    # 2. Define the Agents (Now passing the local_llm)
    researcher = Agent(
        role='Senior Research Analyst',
        goal=f'Uncover cutting-edge developments in {topic}',
        backstory='You work at a leading tech think tank. Your expertise is identifying emerging trends.',
        verbose=True,
        allow_delegation=False,
        llm=local_llm
    )

    writer = Agent(
        role='Tech Content Strategist',
        goal=f'Craft a compelling article on {topic}',
        backstory='You are a renowned content creator known for turning complex tech into engaging stories.',
        verbose=True,
        allow_delegation=False,
        llm=local_llm
    )

    # 3. Define the Tasks
    task1 = Task(
        description=f'Conduct a comprehensive analysis of {topic}.',
        expected_output='A full report with main trends and key players.',
        agent=researcher
    )

    task2 = Task(
        description=f'Using the research from task 1, write an engaging blog post on {topic}.',
        expected_output='A 3-paragraph blog post formatted in markdown.',
        agent=writer
    )

    # 4. Assemble the Crew
    crew = Crew(
        agents=[researcher, writer],
        tasks=[task1, task2],
        verbose=True,
        process=Process.sequential 
    )

    # 5. Kickoff the process
    result = crew.kickoff()
    return str(result)