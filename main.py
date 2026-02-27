import os
from dotenv import load_dotenv
from crewai import Agent, Task, LLM, Crew, Process

# Correct tool import for 2026
from crewai.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatOllama
from langchain_openai import ChatOpenAI

from crewai_tools import TavilySearchTool

load_dotenv()

# Initialize LLM

llm = ChatGoogleGenerativeAI(
    model="gemini/gemini-3-flash-preview", api_key=os.getenv("GOOGLE_API_KEY")
)
# llm = LLM(
#     model="llama3:latest",  # prefix with ollama/
#     base_url="http://localhost:11434"
# )


# Initialize Search
tavily_tool = TavilySearchTool(search_depth="advanced")


# --- CUSTOM TOOL ---
@tool("FileCreationTool")
def create_project_files(project_code: str, requirements: str, topic_name: str) -> str:
    """Creates individual main.py and requirements.txt files."""
    folder_path = f"output/{topic_name.replace(' ', '_')}_project"
    os.makedirs(folder_path, exist_ok=True)

    with open(os.path.join(folder_path, "main.py"), "w", encoding="utf-8") as f:
        f.write(project_code)
    with open(
        os.path.join(folder_path, "requirements.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(requirements)

    return f"Files successfully created in: {folder_path}"


# --- MAIN EXECUTION ---
def run_edu_system():
    # raw_topic = input("Enter Topic: ")
    # duration = input("Enter Duration: ")
    raw_topic = "decorators in python"
    duration = "15 min"

    # AGENTS - Ensure role, goal, and backstory are all present strings
    researcher = Agent(
        role="Technical Researcher",
        goal=f"Find current tutorials and blogs about {raw_topic}.",
        backstory="You are an expert at vetting technical content and finding high-quality code examples.",
        tools=[tavily_tool],
        llm=llm,
        verbose=True,
    )

    writer = Agent(
        role="Technical Content Writer",
        goal="Synthesize research into a professional 9-section educational guide.",
        backstory="You are a master educator who explains code line-by-line and follows strict structural templates.",
        llm=llm,
        verbose=True,
    )

    filesmith = Agent(
        role="Project Architect",
        goal="Convert lesson code into actual runnable Python files.",
        backstory="You are a DevOps specialist focused on providing clean, separate starter files for students.",
        tools=[create_project_files],
        llm=llm,
        verbose=True,
    )

    # TASKS - Note: expected_output is a REQUIRED field now
    t1 = Task(
        description=f"Analyze top blog results for {raw_topic}.",
        expected_output="A summarized research report with key concepts and code links.",
        agent=researcher,
    )

    t2 = Task(
        description=f"Write a {duration} lesson on {raw_topic} using the 9-section structure.",
        expected_output="A full Markdown educational document.",
        agent=writer,
        context=[t1],
    )

    t3 = Task(
        description=f"Create individual files for {raw_topic} using the FileCreationTool.",
        expected_output="Confirmation of the file paths for main.py and requirements.txt.",
        agent=filesmith,
        context=[t2],
    )

    # Crew
    crew = Crew(
        agents=[researcher, writer, filesmith],
        tasks=[t1, t2, t3],
        process=Process.sequential,
        verbose=True,
    )

    print(f"\n--- Starting Generation for {raw_topic} ---\n")
    crew.kickoff()

    # Save each agent's output as a markdown file: <topic>_<agent_role>.md
    topic_slug = raw_topic.replace(" ", "_")
    tasks_agents = [
        (t1, researcher),
        (t2, writer),
        (t3, filesmith),
    ]

    for task, agent in tasks_agents:
        try:
            content = (
                task.output.raw if hasattr(task.output, "raw") else str(task.output)
            )
            agent_name = agent.role.replace(" ", "_").lower()
            md_filename = f"output/{topic_slug}_{agent_name}.md"
            with open(md_filename, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Markdown saved: {md_filename}")
        except Exception as e:
            print(f"Failed to save output for {agent.role}: {e}")


if __name__ == "__main__":
    if not os.path.exists("output"):
        os.makedirs("output")
    run_edu_system()
