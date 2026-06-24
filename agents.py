from crewai import Agent
from tools import yt_tool
## Create Senior Blog content researcher:

import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"]="gpt-4-0125-preview"

blog_researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video content for topic{topic}',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI DataScience, Machine Learning and Gen AI"
    ),
    tools=[yt_tool],
    allow_delegation=True
)

## create a senior blog writing agent:
blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video{topic}',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics,you craft,engaging narratives that captivates and educate, bringing a new discoveries to light in an accessible manner. "
    ),
    tools=[yt_tool],
    allow_delegation=False
)