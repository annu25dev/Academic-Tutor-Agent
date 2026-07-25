from crewai import Task
from .agent import quiz_agent
from Pydantic_models import QuizOutput


def quiz_task(student_question: str, student_profile: str = "None", previous_learning: str = "None",previous_conversation: str ="None"):
    

    return Task(
        description=f"""
        Analyze the student request: '{student_question}' and build a personalized 5-question quiz.
        
        Personalization Parameters:
        - Student Profile Context: {student_profile}
        - Previous Learning History: {previous_learning}
        -previous conversation:{previous_conversation}

        
        Requirements:
        - Strictly restrict question types to: Multiple Choice (MCQs), Fill-in-the-blanks, or One-word answers. Do NOT generate long-form subjective questions.
        - Base the quiz questions entirely on the provided student profile and previous learning history to keep it highly personalized.
        - ALWAYS use the Academic RAG Tool first before generating a quiz.
        - Read the retrieved context carefully.
        - If relevant context is available, generate quiz questions ONLY from the retrieved notes.
        - If no relevant context is retrieved, generate quiz questions using your own knowledge.
        - Read the retrieved syllabus or study material carefully.
        - If relevant context is retrieved, generate the QUIZ using ONLY the document(s) that are directly relevant to the student's current request.
        - Ignore any retrieved document that is unrelated or only partially related to the student's question, even if it is returned by the RAG tool. Do not mix information from multiple documents unless they discuss the same topic.
        - If multiple documents are retrieved, first determine which document best matches the student's query, and generate the quiz only from that document.
        - Use previous conversation ONLY when the current question is a follow-up.
        - If the current question introduces a completely new topic, ignore unrelated previous conversation.
        - Never combine two unrelated topics into one answer.
        - Format the quiz using Markdown.
        - Use short headings and bullet points.
        - Include 2 to 5 relevant emojis in every quiz (e.g., 📝, 🎯, ✅, 💡, ❓).
        - Use emojis mainly in the title and section headings.
        - Do not overuse emojis or place one on every line.
        - Document Source Rules:
            1. The Academic RAG Tool returns both "context" and "sources".
            2. Mention a document source ONLY if the RAG Tool returns a non-empty "sources" list.
            3. Use ONLY the exact filename(s) returned by the RAG Tool.
            4. Never invent, infer, or guess document names, textbooks, websites, video lectures, or other references.
            5. Never use previous conversation as a source.
            6. If the RAG Tool returns an empty source list, do NOT include a "Source" or "Document Source" section.
        """,
        expected_output=
        """
        Create a personalized 5-question quiz.
        The quiz should include:
        - 📝 A title.
        - 🎯 Difficulty level.
        - Exactly 5 questions.
        - Each question should include:
        • ❓ Question
        • Options
        • ✅ Correct answer
        • 💡 Brief explanation
        - Format the quiz using strictly Markdown format.
        - Include a "📄 Source" section ONLY if the Academic RAG Tool returns a non-empty "sources" list.
        - If the "sources" list is empty, omit the entire Source section completely.
        - Use 2 to 5 relevant emojis naturally.
        """,
        agent=quiz_agent,
        output_pydantic=QuizOutput
    )