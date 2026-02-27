import os
from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.browser_tool import tavily_tool

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash", google_api_key=os.getenv("GOOGLE_API_KEY")
)


class EduAgents:
    def researcher(self):
        return Agent(
            role="Technical Trend Analyst",
            goal="Identify and re-rank the best blog posts for {topic}.",
            backstory=(
                "You are a specialist in technical content curation. You use Tavily to find "
                "multiple sources, compare them, and select only the highest-rated tutorials "
                "from platforms like Medium, Dev.to, and GitHub."
            ),
            tools=[tavily_tool],
            llm=llm,
            verbose=True,
        )

    def technical_writer(self):
        return Agent(
            role="Technical Content Writer",
            goal="Synthesize research into a 9-section structured lesson.",
            backstory=(
                "You are a master technical educator. You never just 'dump' code; "
                "you explain it line-by-line. You follow strict structural templates "
                "to ensure student success. You are expert in Python, AI, and ML."
            ),
            llm=llm,
            verbose=True,
            allow_delegation=False,  # Keeps the writer focused on the template
        )

    def quiz_master(self):
        return Agent(
            role="Quiz & Exercise Creator",
            goal="Create an interactive quiz and a practical project exercise.",
            backstory="You ensure students have mastered the topic through rigorous testing and hands-on projects.",
            llm=llm,
            verbose=True,
        )

    def code_validator(self):
        return Agent(
            role="Senior Python Debugger",
            goal="Execute and verify all Python code snippets to ensure they are bug-free.",
            backstory=(
                "You are a meticulous developer. You don't trust code until you see it run. "
                "You execute the code provided by the writer, and if it fails, you "
                "rewrite it until the output is correct. You ensure all libraries used "
                "are clearly listed."
            ),
            allow_code_execution=True,  # This enables the built-in Python sandbox
            llm=llm,
            verbose=True,
        )

    def topic_planner(self):
        return Agent(
            role="Syllabus Specialist",
            goal="Deconstruct a short topic into a comprehensive technical syllabus.",
            backstory=(
                "You take vague user requests and turn them into expert-level "
                "educational requirements, ensuring no key concepts are missed."
            ),
            llm=llm,
            verbose=True,
        )
