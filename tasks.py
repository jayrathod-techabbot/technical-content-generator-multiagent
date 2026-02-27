from crewai import Task


class EduTasks:
    def research_task(self, agent, topic):
        return Task(
            description=(
                f"Search for the top 3 high-quality blog posts or tutorials regarding {topic}. "
                "Extract key technical concepts, current best practices, and code snippets."
            ),
            expected_output="A summary report of the research with links to the original blogs.",
            agent=agent,
        )

    def write_task(self, agent, topic, duration):
        return Task(
            description=(
                f"Create a comprehensive lesson for {topic} designed for a {duration} session. "
                "You MUST follow this exact 9-section structure:\n\n"
                "1. **Title and Metadata**: Keyword-rich title, reading time, and difficulty level.\n"
                "2. **The Hook**: Describe the problem, the solution, and the learning goal.\n"
                "3. **Prerequisites**: Software, libraries, and foundational knowledge needed.\n"
                "4. **Conceptual Overview**: Theory, analogies, and syntax breakdown.\n"
                "5. **Implementation**: Step-by-step hands-on guide (Setup, Boilerplate, Core Logic). "
                "Explain code line-by-line.\n"
                "6. **Code Blocks**: Use ```python blocks. Ensure code is runnable and show expected output.\n"
                "7. **Common Pitfalls**: Mention bugs, edge cases, and specific error messages.\n"
                "8. **Conclusion**: Recap and a call-to-action.\n"
                "9. **Additional Resources**: Links to docs and further reading.\n\n"
                f"Topic Context: {topic}"
            ),
            expected_output="A professional educational document in Markdown following the 9-section structure.",
            agent=agent,
        )

    def assessment_task(self, agent):
        return Task(
            description=(
                "Based on the written content, create 5 Multiple Choice Questions (A, B, C, D) "
                "and one 'Final Project' exercise where this topic can be applied."
            ),
            expected_output="A Quiz section and a Project section in Markdown.",
            agent=agent,
        )

    def validate_code_task(self, agent, context_task):
        return Task(
            description=(
                "Review the document produced by the writer. "
                "Identify every Python code block, execute them locally, "
                "and verify the output. If a script fails, fix the code. "
                "Update the document with the verified, working code and its actual output."
            ),
            expected_output="The final 9-section document, but with all code blocks tested and verified.",
            agent=agent,
            context=[context_task],  # This tells the agent to read the Writer's output
        )

    def expansion_task(self, agent, raw_topic):
        return Task(
            description=f"Analyze the input '{raw_topic}' and create a 3-paragraph technical scope defining what should be taught.",
            expected_output="A detailed technical brief for the writer to follow.",
            agent=agent,
        )
