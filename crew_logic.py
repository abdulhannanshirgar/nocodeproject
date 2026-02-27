import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

# Load environment variables
load_dotenv()

def create_summary_crew(text_to_summarize):
    # LLM configuration as requested by the user
    llm = LLM(
        model="gemini/gemini-2.5-flash",
        temperature=0.7
    )
    
    # 1. Define the Agent
    summarizer = Agent(
        role='Professional Content Summarizer',
        goal='Create concise, accurate, and engaging summaries of the provided text.',
        backstory='''You are an expert editor with a knack for distilling complex information 
        into clear and digestible summaries. You focus on the most important points and 
        maintain the original context and tone.''',
        llm=llm,
        allow_delegation=False,
        verbose=True
    )

    # 2. Define the Task
    summarization_task = Task(
        description=f'''Summarize the following text accurately and concisely. 
        Focus on the main themes and key takeaways.
        
        TEXT TO SUMMARIZE:
        {text_to_summarize}''',
        expected_output='A clear and concise summary of the provided text (approx. 2-3 paragraphs or bullet points).',
        agent=summarizer
    )

    # 3. Instantiate the Crew
    crew = Crew(
        agents=[summarizer],
        tasks=[summarization_task],
        process=Process.sequential,
        verbose=True
    )

    return crew