from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer

# Research Task
research_task = Task(
    description=(
        "Search YouTube (using queries like 'site:youtube.com {topic}') to identify "
        "the top, most relevant videos on {topic}. "
        "Gather detailed information, key takeaways, and video links."
    ),
    expected_output='A comprehensive 3-paragraph report based on top YouTube videos about {topic}, including video titles and links.',
    tools=[yt_tool],
    agent=blog_researcher,
)

# Writing Task
write_task = Task(
    description=(
        "Using the research gathered from YouTube videos on {topic}, "
        "write an engaging and informative blog post."
    ),
    expected_output='A well-structured markdown blog post summarizing the top YouTube insights on {topic}.',
    tools=[yt_tool],
    agent=blog_writer,
    async_execution=False,
    output_file='new-blog-post.md'
)
