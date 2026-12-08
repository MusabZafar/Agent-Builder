from crewai import Agent
from tools import yt_tool

blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='Search across all of YouTube to find the most relevant videos and content for the topic {topic}',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in discovering and understanding top videos in AI, Data Science, "
        "Machine Learning, and Gen AI across YouTube and providing detailed insights."
    ),
    tools=[yt_tool],
    allow_delegation=True
)

blog_writer = Agent(
    role='Writer',
    goal='Narrate compelling tech stories about the videos on {topic}',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False
)
