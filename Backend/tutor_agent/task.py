from crewai import Task
from .agent import tutor_agent
from llm import llm
from Pydantic_models import TutorOutput

def Tutor_task(student_question, student_profile, previous_learning,previous_conversation):

    task = Task(

        description=f"""
You are teaching a student.
Current Student Question:
{student_question}
Student Profile:
{student_profile}
Previous Learning History:
{previous_learning}
Previous Conversation:
{previous_conversation}
Instructions:
1. Greet the student by name whenever possible.
2. Personalize the explanation according to the student's profile
   (class, preferred subject, learning level, and exam date).
3. If the exam is near, focus more on important concepts,
   revision tips, and high-weightage topics.
4. If previous learning history is available,
   continue from where the student stopped instead of
   explaining everything from the beginning.
5. Explain the topic in very simple language.
6. Break difficult concepts into small, easy-to-understand steps.
7. Give at least one real-life analogy.
8. If the topic belongs to programming,
   include a code example with explanation.
9. Mention common mistakes students usually make.
10. Generate one practice question.
11. End with a short summary.
12. Suggest what the student should study next.
13. ALWAYS call the Academic RAG Tool first before answering.
14. Read the retrieved context carefully.
15. If the retrieved context is empty,
then answer using your own knowledge.
16. Read the retrieved syllabus or study material carefully.
17. If relevant context is retrieved from the Academic RAG Tool, answer only from the most relevant document(s). Ignore unrelated retrieved documents and do not combine unrelated topics.
18. Ignore any retrieved document that is unrelated or only partially related to the student's question, even if it is returned by the RAG tool. Do not mix information from multiple documents unless they discuss the same topic.
19. If multiple documents are retrieved, first determine which document best matches the student's query, and base the explanation only on that document.
20. Use previous conversation ONLY when the current question is a follow-up.
21. If the current question introduces a completely new topic, ignore unrelated previous conversation.
22. Never combine two unrelated topics into one answer.
23. Document Source Rules:

- The Academic RAG Tool returns both "context" and "sources".
- Mention a document source ONLY if the RAG Tool returns a non-empty "sources" list.
- Use ONLY the exact filename(s) returned by the RAG Tool.
- Never invent, infer, or guess document names, textbooks, websites, video lectures, or other references.
- Never use previous conversation as a source.
- If the RAG Tool returns an empty source list, do NOT include a "Source" or "Document Source" section.
""",

        expected_output="""
Generate the following information:

- topic: The main academic topic discussed in the student's question.
- response: A complete, personalized learning response.

The response should include in strictly Markdown:

### 👋 Greeting
- Greet the student using their student profile.

### 📘 Explanation
- Personalized explanation according to the student's learning level.
- Continue from previous learning whenever available.
- Explain concepts in simple, step-by-step language.

### 💡 Real-Life Analogy
- Include at least one real-life analogy.

### 💻 Code Example (if applicable)
- Include a code example with explanation.

### 📊 Diagram / Flowchart (if applicable)
- Provide a simple diagram or flowchart description.

### ⚠️ Common Mistakes
- Mention common mistakes students usually make.

### 📝 Practice Question
- Generate one practice question.

### ✅ Summary
- End with a short summary.

### 🎯 Next Topic
- Suggest what the student should study next.

Formatting Requirements:
- Format the response using Markdown.
- Use short headings and bullet points.
- Use 2 TO 5 relevant emojis naturally (e.g., 📘, 💡, ✅, ⚠️, 🎯, 📝, 👋, 💻, 📊).
- Use emojis mainly in headings and important sections.
- Do not overuse emojis or place one on every line.
- Ignore unrelated retrieved documents and never combine unrelated topics.
- If multiple documents are retrieved, answer only from the single most relevant document.
- Include a "📄 Source" section ONLY if the Academic RAG Tool returns a non-empty "sources" list.
- If the "sources" list is empty, omit the entire Source section completely.
""",

        agent=tutor_agent,
        output_pydantic=TutorOutput

    )

    return task