import os
from google import genai
from dotenv import load_dotenv
from core.rag_retrieval import get_curriculum_context

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

LANGUAGE_MAP = {
    "en": "English",
    "yo": "Yoruba",
    "ig": "Igbo",
    "ha": "Hausa"
}

def generate_lesson_plan(topic: str, grade: str, subject: str, language: str = "en") -> str:
    """
    Generate a complete lesson plan with RAG support

    Args:
        topic: Lesson topic (e.g., "Introduction to Fractions")
        grade: Grade level (e.g., "JSS 1")
        subject: Subject name (e.g., "Mathematics")
        language: Language code (default: "en")

    Returns:
        Formatted lesson plan as markdown string
    """

    try:
        language_name = LANGUAGE_MAP.get(language, "English")
        
        # 1. Retrieve curriculum context using RAG
        curriculum_query = (
            f"{subject} {grade} {topic} performance objectives content teaching activities"
        )
        context_data = get_curriculum_context(
            query=curriculum_query, top_k=3, subject=subject
        )

        curriculum_context = context_data.get("context", "")

        # 2. Build the lesson prompt (always, regardless of curriculum_context)
        curriculum_section = ""
        if curriculum_context:
            curriculum_section = f"""
            **INSTRUCTIONS FOR CURRICULUM ALIGNMENT (CRITICAL):**
            You **MUST** use the following curriculum guidelines to inform the Learning Objectives, Key Competencies, and Content Knowledge sections.

            RELEVANT CURRICULUM GUIDELINES:
            {curriculum_context}
            """
        
        lesson_prompt = f"""
        **LESSON PLAN GENERATOR: NIGERIAN CURRICULUM ALIGNMENT**

        Your task is to create a detailed, ready-to-use lesson plan for a Nigerian classroom. The final output must be a single, structured document (NOT A TABLE) following the required chronological sections.

        **LANGUAGE MANDATE (CRITICAL):**
        The entire lesson plan, including instructions, activities, and questions, MUST be generated in the {language_name} language.

        {curriculum_section}

        **LESSON DETAILS:**
        - Topic: {topic}
        - Grade Level: {grade}
        - Subject: {subject}
        - **Duration**: [Please fill in the total lesson time, e.g., 40 minutes or 80 minutes]

        **OUTPUT STRUCTURE MANDATE:**

        1.  **LESSON TITLE**: [Provide a clear, engaging title.]

        2.  **LEARNING OBJECTIVES (SMART)**:
            -   List 3-5 specific, measurable objectives.
            -   Use action verbs (e.g., explain, identify, demonstrate).
            -   **MUST be aligned with the RELEVANT CURRICULUM GUIDELINES if provided.**

        3.  **KEY COMPETENCIES & SKILLS**:
            -   List 3-5 cross-cutting competencies (e.g., Critical Thinking, Collaboration, Digital Literacy).
            -   Specify core skills students will master (e.g., data analysis, oral presentation).

        4.  **RESOURCES & MATERIALS**:
            -   List all required materials (e.g., textbooks, local objects).
            -   **CRITICAL:** Prioritize low-cost/no-cost resources feasible for a typical Nigerian school setting.

        5.  **BUILDING BACKGROUND / CONNECTION TO PRIOR KNOWLEDGE**:
            -   Briefly state the assumed prior knowledge and the hook activity to connect it to the new lesson.

        6.  **LESSON CONTENT (Key Concepts)**:
            -   Define key vocabulary and concepts for the teacher's reference.
            -   Summarize the core knowledge students will acquire.

        7.  **LESSON DEVELOPMENT (Chronological Flow)**:
            
            The lesson must be broken down into five distinct phases, designed to fit the **Duration** specified above. Do not include individual time allocations for these parts.

            * **Introduction/Hook**:
                * Teacher Activity: [Specific step-by-step instruction.]
                * Student Activity: [Expected student actions.]

            * **Main Teaching (Presentation)**:
                * Teacher Activity: [Step-by-step explanation, must include **Nigerian Context Examples**.]
                * Student Activity: [Expected student actions, like note-taking or discussion.]

            * **Guided Practice**:
                * Teacher Activity: [Structured task where the teacher supports student application.]
                * Student Activity: [Group work, solving problems with teacher guidance.]

            * **Independent Practice**:
                * Teacher Activity: [Set up task for individual application.]
                * Student Activity: [Hands-on application, problem-solving without direct support.]

            * **Lesson Closure/Wrap-up**:
                * Teacher Activity: [Summary of major points, final review.]
                * Student Activity: [Class review, summarizing key takeaways.]

        8.  **ASSESSMENT / EVALUATION**:
            -   Method: [How understanding will be checked (e.g., oral Q&A, written exercise).]
            -   **Success Criteria**: [What evidence proves the objectives were met?]
            -   Sample Questions: [3 Sample Assessment Questions, must align with objectives.]

        9.  **ASSIGNMENT**:
            -   [Relevant homework or next-step activity.]

        **IMPORTANT GUIDELINES:**
        -   **Localization:** Integrate specific **Nigerian cultural contexts, events, and daily life examples** into the Content and Activities sections.
        -   **Practicality:** Make the plan feasible for a class of **30-50 students** with **basic resources**.

        LESSON PLAN:
        """

        # 3. Generate with Gemini
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp",
            contents=lesson_prompt,
        )

        if response and response.text:
            lesson_plan = response.text.strip()
            return lesson_plan
        else:
            return "Could not generate lesson plan. Please try again."

    except Exception as e:
        return f"Error generating lesson plan: {str(e)}"