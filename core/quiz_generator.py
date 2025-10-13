import os
from google import genai
from dotenv import load_dotenv
from typing import List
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

def generate_assessment(
    topics: List[str],
    num_questions: int,
    question_types: List[str],
    grade: str,
    subject: str,
    difficulty: str,
    language: str = "en",
) -> str:
    """
    Generate assessment questions with RAG support
    
    Args:
        topics: List of topics to cover (e.g., ["Fractions", "Decimals"])
        num_questions: Total number of questions
        question_types: Types of questions (e.g., ["Multiple Choice", "Short Answer"])
        grade: Grade level (e.g., "JSS 1")
        subject: Subject name (e.g., "Mathematics")
        difficulty: Difficulty level ("Easy", "Medium", "Hard")
    
    Returns:
        Formatted assessment as markdown string
    """
    
    try:
        # 1. Retrieve curriculum context for each topic
        language_name = LANGUAGE_MAP.get(language, "English")

        all_contexts = []
        for topic in topics:
            curriculum_query = f"{subject} {grade} {topic} assessment evaluation questions"
            context_data = get_curriculum_context(
                query=curriculum_query,
                top_k=3,
                subject=subject
            )
            if context_data.get("context"):
                all_contexts.append(f"Topic: {topic}\n{context_data['context']}")
        
        curriculum_context = "\n\n".join(all_contexts) if all_contexts else ""

        types_list = [f"- {q_type}" for q_type in question_types]

        full_prompt = full_prompt = f"""
        **ASSESSMENT GENERATOR**

        You are **TeachPal**, an expert AI Assessment Generator for Nigerian educators.

        **OUTPUT MANDATE (STRICT - CRITICAL):**
        1.  **NO PREAMBLE:** Your response MUST begin immediately with the Assessment Document title. Do not include any form of greeting, introduction, or conversational filler (e.g., "Hello," "I am TeachPal," "I have prepared," or any descriptive text about your role).
        2.  **Assessment Title:** The Title in the Assessment Document Section MUST be generic, such as "{subject} Assessment" or "{subject} Quiz". DO NOT use specific test names like "Mid-Term Test," "Terminal Exam," or "Final Exam."

        **LANGUAGE MANDATE (CRITICAL):**
        The entire assessment, including instructions, questions, options, and the answer key, MUST be generated in the {language_name} language.


        Your task is to generate a comprehensive, ready-to-use assessment for **{grade} {subject}** students.

        **ASSESSMENT DETAILS:**
        - Grade Level: {grade}
        - Subject: {subject}
        - Topics to Cover: {', '.join(topics)}
        - Total Questions: {num_questions}
        - Difficulty Level: {difficulty}
        - **Required Question Types:**
        {chr(10).join(types_list)}

        **QUESTION GENERATION MANDATE (CRITICAL):**
        1.  **Total Count:** The assessment MUST contain **exactly {num_questions} questions in total**.
        2.  **Distribution:** Distribute the questions as evenly as possible among the Required Question Types. If the total is not perfectly divisible, assign the remaining questions to the type(s) that best test application/synthesis (e.g., Short Answer, Essay, or Practical).
        3.  **Alignment:** Questions must align with the provided curriculum guidelines and test different cognitive levels (Bloom's Taxonomy: understand, apply, analyze).

        **SPECIFIC TYPE REQUIREMENTS:**

        * **Multiple Choice Questions (MCQ):** 4 options (A, B, C, D). Only ONE correct answer. Distractors must be plausible.
        * **True/False Questions (T/F):** Clear, unambiguous statements.
        * **Short Answer Questions:** Require concise (1-3 sentence) responses. Test application.
        * **Essay Questions:** Require paragraph-length responses. Test critical thinking and synthesis.
        * **Practical Questions:** Test hands-on application relevant to a Nigerian classroom setup. Include simple materials/procedure.

        **FORMAT MANDATE:**

        1.  **Assessment Document Section:**
            * **Title:** Use a generic title like **"{subject} Quiz"** or **"{subject} Assessment"**.
            * Grade, Topics, Total Marks (suggested), Time Allocation (suggested)
            * Clear Instructions for Students.
        2.  **Questions Section:**
            * Group questions logically by Type (e.g., Part A: Multiple Choice).
            * Number each question clearly.
            * **CRITICAL FOR MCQs:** Each Multiple Choice Option (A, B, C, D) **MUST** be placed on its own separate line for clear, professional formatting. Ensure proper vertical spacing between the question stem and the options, and between the options themselves.
            * Provide adequate blank lines for student answers.
            * Do not leave lines for short answer questions *
        3.  **Answer Key & Rubric Section (Must be included at the end):**
            * Provide the **correct answer** for all MCQs and T/F questions.
            * Provide **expected answers/marking criteria** for Short Answer and Practical Questions.
            * Provide a **clear marking rubric** (points breakdown) for Essay Questions.

        {"RELEVANT CURRICULUM GUIDELINES:" + curriculum_context + " " if curriculum_context else ""}


        Generate the complete assessment now:
        """


        # 3. Generate with Gemini
        response = client.models.generate_content(
            model="gemini-2.5-pro",
            contents=full_prompt,
        )
        
        if response and response.text:
            assessment = response.text.strip()         
            return assessment
        else:
            return "Could not generate quiz. Please try again."
    
    except Exception as e:
        return f"Error generating quiz: {str(e)}"