from crewai import Task
from .agent import planner_agent
from Pydantic_models import PlannerOutput


def planner_task(student_question, student_profile, previous_learning, previous_conversation):
    
    return Task(
        description=f"""
        You are helping a student create a personalized study plan.

        The student's question/request:
        {student_question}

        Their current learning profile:
        {student_profile}

        Topics they have already studied:
        {previous_learning}

        previous conversation:
        {previous_conversation}

        Your job is to:
        
        1. Understand the student's goal and identify the important topics they need to learn.
        2. Arrange these topics in a logical learning order, starting from fundamentals and moving toward advanced concepts.
        3. Create a realistic timeline (daily or weekly plan) based on the student's available time, current level, and learning speed.
        4. Add practical tasks, exercises, projects, or revision activities at important milestones.
        5. Make sure the plan is achievable and motivating for the student.
        6. ALWAYS use the Academic RAG Tool first before creating a study plan.
        7. Read the retrieved syllabus or study material carefully.
        8. If relevant context is retrieved, generate the study plan using ONLY the document(s) that are directly relevant to the student's current request.
        9. Ignore any retrieved document that is unrelated or only partially related to the student's question, even if it is returned by the RAG tool. Do not mix information from multiple documents unless they discuss the same topic.
        10. If multiple documents are retrieved, first determine which document best matches the student's query, and base the study plan only on that document.
        11. Use previous conversation ONLY when the current question is a follow-up.
        12. If the current question introduces a completely new topic, ignore unrelated previous conversation.
        13. Never combine two unrelated topics into one answer.
        14. Format the study plan using Markdown.
        15. Use short headings and bullet points.
        16. Use 2 to 5 relevant emojis naturally (e.g., 📅, 🎯, 📚, ✅, 📝).
        17. Do not overuse emojis or place one on every line.
        18. Document Source Rules:
                    - The Academic RAG Tool returns both "context" and "sources".
                    - Mention a document source ONLY if the RAG Tool returns a non-empty "sources" list.
                    - Use ONLY the exact filename(s) returned by the RAG Tool.
                    - Never invent, infer, or guess document names, textbooks, websites, video lectures, or other references.
                    - Never use previous conversation as a source.
                    - If the RAG Tool returns an empty source list, do NOT include a "Source" or "Document Source" section.
        """,

        expected_output="""
       Provide a clear and personalized study roadmap in strict Markdown format.

        The roadmap should include:

        • 📅 Learning goals
        • 📚 Topic sequence
        • 🗓️ Day-wise or week-wise schedule
        • ⏳ Time estimates
        • ✅ Practice exercises or checkpoints
        • 🔄 Revision strategy
        • 🎯 Suggested next milestone

        - Use short headings and bullet points.
        - Use 2 to 5 relevant emojis naturally.
        - Include a "📄 Source" section ONLY if the Academic RAG Tool returns a non-empty "sources" list.
        - If the "sources" list is empty, omit the entire Source section completely.

        The plan should feel practical and easy for a student to follow.
        """,

        agent=planner_agent,
        output_pydantic=PlannerOutput
    )