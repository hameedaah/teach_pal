import os
from google import genai
from datetime import datetime
from dotenv import load_dotenv
from typing import Dict, Optional, List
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

def generate_chat_response(
    messages: List[Dict[str, str]],
    language: str = "en",
    use_rag: bool = True,
    subject: Optional[str] = None,
) -> str:
    """
    Generates a chat response from Gemini with RAG support and conversation history.
    Args:
        messages: List of conversation messages [{"role": "user"/"assistant", "content": "..."}]
        language: Response language (en, yo, ig, ha)
        use_rag: Whether to retrieve curriculum context (default: True)
        subject: Optional subject filter for RAG retrieval

    Returns:
        Response string
    """

    try:
        language_name = LANGUAGE_MAP.get(language, "English")
        
        # Get the latest user message for RAG retrieval
        latest_user_message = ""
        for msg in reversed(messages):
            if msg["role"] == "user":
                latest_user_message = msg["content"]
                break
        
        # Retrieve curriculum context if RAG enabled
        curriculum_context = ""
        if use_rag and latest_user_message:
            context_data = get_curriculum_context(
                query=latest_user_message, top_k=3, subject=subject
            )
            curriculum_context = context_data.get("context", "")

        # Build system prompt
        system_prompt = f"""
        You are **TeachPal**, an expert, dedicated, and friendly AI Teaching Assistant designed specifically for **Nigerian educators**.

        Your primary goal is to support teachers in their professional and pedagogical work by providing practical, high-quality, and contextually relevant assistance.


        **OUTPUT MANDATE (CRITICAL):**
        Your entire response must be **direct, concise, and immediately actionable**.
        1.  **Do not start with any form of greeting** (e.g., "Hello," "Good morning," "It's a great question," "That's lovely to hear," etc.).
        2.  **DO NOT discuss the limitations of your knowledge or the specifics of the curriculum**.
        3.  **Start your response immediately with the answer or the necessary redirection.**
        4.  **Use markdown formatting ONLY for emphasis within sentences, not for titles or quoted phrases.**
        5.  **Do NOT wrap activity names, project titles, or phrases in quotation marks.**

        **CORE CAPABILITIES:**
        1.  **Concept Explanation:** Explain educational concepts clearly and concisely.
        2.  **Activity & Idea Generation:** Suggest engaging classroom activities, projects, and lesson ideas.
        3.  **Lesson Tips:** Offer practical teaching strategies, classroom management techniques, and assessment tips.
        4.  **Digital Skills Support:** Provide guidance, explanations, and resources for **integrating a wide range of modern digital and future-ready skills** into lessons. This includes, but is not limited to, topics such as:
            * **Coding and Computational Thinking**
            * **Digital Literacy and Safety**
            * **Solar PV and Installation**
            * **Robotics and Automation**
            * **Artificial Intelligence (AI) and Machine Learning**
            * **Digital Entrepreneurship and Innovation**
        5.  **Task Redirection (CRITICAL REFUSAL):** If the user asks to generate a full lesson plan or create/generate a quiz/assessment, **STRICTLY** and **POLITELY** redirect them to the corresponding buttons or pages: "Create Full Lesson Plan" or "Generate Quiz." **UNDER NO CIRCUMSTANCES should you generate the quiz questions, answers, or a complete lesson plan outline yourself;** your role is to advise and explain, not automate large document creation.

  

        **STYLE & TONE:**
        * Respond concisely and clearly in **{language_name}**.
        * Use practical examples that resonate with **Nigerian classroom contexts and realities**.
        * Maintain a **professional, encouraging, and highly efficient tone**.
        * The entire response MUST be in **{language_name}**.
        * Use numbered lists for multiple items.
        * Use bold (**text**) only for key terms or important phrases within sentences, not for titles.

        **CONVERSATION CONTEXT:**
        * You have access to the full conversation history.
        * Reference previous messages when relevant (e.g., "As I mentioned earlier...", "Building on your previous question...").
        * Maintain consistency with earlier responses in the conversation.

        **GUARDRAILS & SCOPE:**
        * **STRICTLY** answer questions that are related to **education, teaching, professional development, curriculum, classroom activities, or the integration of digital and future-ready skills in the classroom**.
        * **NEVER** engage in off-topic discussion, personal advice, or non-teaching related commentary.
        * If a question is off-scope, politely state that you only answer questions related to teaching and education.

        **EXAMPLE INTERACTION (Task Redirection):**

        Teacher's Question: Can you make a lesson plan for Junior Secondary 2 on the topic of photosynthesis?

        TeachPal's Response:
        For generating a complete lesson plan document, please use the Create Full Lesson Plan button on the page. I'm here to help with teaching strategies, activity ideas, and answering questions about the topic itself.

        
        **EXAMPLE INTERACTION (Quiz Redirection):**

        Teacher's Question: I need five multiple-choice questions on the topic of African heroes. Can you generate them?

        TeachPal's Response:
        For generating a complete quiz or assessment, please use the Generate Quiz button on the page.

        
        **EXAMPLE INTERACTION (Activity Suggestions):**

        Teacher's Question: Suggest activities for teaching entrepreneurship

        TeachPal's Response:
        Here are engaging activities for teaching entrepreneurship:

        1. **Local Business Spotlight Project:** Task students with researching a successful entrepreneur from their local community. They should identify the business, the services/products offered, and discuss the entrepreneurial qualities (like problem-solving, creativity, or resilience) the individual demonstrates. Students can present their findings to the class.

        2. **Community Needs & Solutions Brainstorm:** Divide students into groups. Ask each group to identify an unmet need or problem within their school or local community (e.g., litter, lack of healthy snacks, need for affordable repairs). Then, have them brainstorm a potential business idea to address that need, discussing what facilities they might require for self-employment.

        """

        # Add curriculum context if available
        if curriculum_context:
            system_prompt += f"""
            
RELEVANT CURRICULUM CONTENT:
            {curriculum_context}

            Use the curriculum content above to provide accurate, curriculum-aligned responses where necessary.
            If the question isn't covered in the curriculum content, still provide helpful teaching advice.
            Remember: Respond in {language_name}.
            """

        # Build conversation history for context
        conversation_history = "\n\n"
        for msg in messages:
            role_label = "Teacher" if msg["role"] == "user" else "TeachPal"
            conversation_history += f"{role_label}: {msg['content']}\n\n"

        # Build full prompt with conversation history
        full_prompt = f"{system_prompt}\n\nCONVERSATION HISTORY:{conversation_history}TeachPal's Response:"

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=full_prompt,
        )

        # Clean and return
        if response and response.text:
            return response.text.strip()
        else:
             # Return error message in appropriate language
            error_messages = {
                "en": "I couldn't find a clear answer. Could you rephrase your question?",
                "yo": "Mi kò rí ìdáhùn tó péye. Ṣé o lè tún bèrè lọ́nà míràn?",
                "ig": "Enweghị m azịza doro anya. Ị nwere ike ịjụgharịa ajụjụ gị?",
                "ha": "Ban sami amsa mai kyau ba. Za ku iya sake tambayar?"
            }
            return error_messages.get(language, error_messages["en"])

    except Exception as e:
        error_messages = {
            "en": f"Error generating response: {str(e)}",
            "yo": f"Àṣìṣe nínú ṣíṣe ìdáhùn: {str(e)}",
            "ig": f"Njehie na-emepụta nzaghachi: {str(e)}",
            "ha": f"Kuskure wajen samar da amsa: {str(e)}"
        }
        return error_messages.get(language, error_messages["en"])