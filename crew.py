from crewai import Crew,Process
from tools import yt_tool
from agents import blog_researcher,blog_writer
from tasks import research_task,write_task

## Forming the tech-focused crew with some enhanced configurations:
crew=Crew(
    agents=[blog_researcher,blog_writer],
    tasks=[research_task,write_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True
)

## Stratrt Task execution Process:
result=crew.kickoff(input={'topic':'AI vs ML vs DL vs Data Science'})
print(result)