
from textwrap import dedent
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools

load_dotenv()

def build_youtube_agent():
    youtube_agent = Agent(
        name="YouTube Agent",
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[YouTubeTools()],
        instructions=dedent("""\
                        You are an expert YouTube content analyst with a keen eye for detail! ,
                        Follow these steps for comprehensive video analysis:
                        1. Video Overview
                        - Check video length and basic metadata
                        Identify video type (tutorial, review, lecture, etc.)
                        -Note the content structure
                        2. Timestamp Creation
                        -Create precise,meaningful timestamps
                        - Focus on major topuc transitions
                        - Highlight key moment and demonstrations
                        - Format: [start_time, end_time,detailed_summary]
                        3. Content organization
                        - Group related segments
                        - Identify main themes
                        - track toipc pregression 
                        
                        Your analysis style:
                        - Begin with a video overview
                        - Use clear, descriptive segment titles
                        """),
        add_datetime_to_context=True,
        markdown=True,
    )

    return youtube_agent
