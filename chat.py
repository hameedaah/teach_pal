import streamlit as st
from core.chatbot import generate_chat_response
from datetime import datetime
from utils.download import generate_response_pdf
from streamlit_extras.switch_page_button import switch_page
from data.translations import TRANSLATIONS

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def t(key):
    """Get translated text"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

def show_chat_ui():
    """
    Displays chat interface inside any container or tab.
    """
    
    # Initialize processing state
    if "is_processing" not in st.session_state:
        st.session_state.is_processing = False

    col_features, col_chat = st.columns([0.7, 1.8])

    # LEFT COLUMN - Features & Quick Actions
    with col_features:
        # Quick action buttons

        st.markdown(f"## {t('quick_start')}")


        if st.button(f"{t('btn_lesson')}", use_container_width=True, type="primary"):
            st.query_params["page"] = "Lesson Planner"
            st.rerun()

        if st.button(f"{t('btn_assessment')}", use_container_width=True):
            st.query_params["page"] = "Quiz Builder"
            st.rerun()  

        st.markdown("---")
        st.markdown(f"### {t('your_activity')}")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div style='background: #f8fafc; border: 2px solid #e2e8f0; width: 120px; height:125px;
                        padding: 12px; border-radius: 12px; text-align: center; margin-bottom: 12px;'>
                <div style='font-size: 32px; font-weight: 700; color: #1e293b; margin-bottom: 4px;'>
                    19
                </div>
                <div style='font-size: 13px; color: #64748b; font-weight: 500;'>{t('stats_subjects')}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
             st.markdown(f"""
            <div style='background: #f8fafc; border: 2px solid #e2e8f0; width: 120px; height:125px; 
                        padding: 12px; border-radius: 12px; text-align: center; margin-bottom: 12px;'>
                <div style='font-size: 32px; font-weight: 700; color: #1e293b; margin-bottom: 4px;'>
                    50+
                </div>
                <div style='font-size: 13px; color: #64748b; font-weight: 500;'>{t('lesson_plans_created')}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style='background: #f8fafc; border: 2px solid #e2e8f0; width: 120px; height:125px;
                    padding: 12px; border-radius: 12px; text-align: center;'>
            <div style='font-size: 32px; font-weight: 700; color: #1e293b; margin-bottom: 4px;'>
                50+
            </div>
            <div style='font-size: 13px; color: #64748b; font-weight: 500;'>{t('quizzes_generated')}</div>
        </div>
        """, unsafe_allow_html=True)

    # RIGHT COLUMN - Chat Interface
    with col_chat:
        st.markdown(f"## {t('chatbar_placeholder')} ")

        # Chat container
        chat_container = st.container(height=500, border=True)

        with chat_container:
            if not st.session_state.chat_messages:
                # Welcome message
                st.markdown(
                    f"""
                <div style='background: #f3f4f6; padding: 16px; border-radius: 12px; margin-bottom: 12px;'>
                    <div style='font-weight: 600; margin-bottom: 8px;'>
                    {t('intro_title')}
                    </div>
                    <div style='font-size: 14px; color: #6b7280;'>
                    {t('intro_text')}
                    </div>
                </div>
                """,
                    unsafe_allow_html=True,
                )

                # Suggested questions
                st.markdown("**Try asking:**")

                suggestions = t('suggestions')

                for i, suggestion in enumerate(suggestions):
                    if st.button(f"{suggestion}", key=f"suggest_{i}", use_container_width=True, 
                                disabled=st.session_state.is_processing):
                        # Add user message immediately
                        st.session_state.chat_messages.append({
                            "role": "user",
                            "content": suggestion
                        })
                        st.session_state.is_processing = True
                        st.rerun()
            else:
                # Display chat history (exclude the last message if it's still being processed)
                messages_to_display = st.session_state.chat_messages
                
                # If processing and last message is from user, don't show assistant response yet
                if st.session_state.is_processing and messages_to_display[-1]["role"] == "user":
                    # Show all messages except we'll add a loading indicator
                    pass
                
                for idx, msg in enumerate(messages_to_display):
                    if msg["role"] == "user":
                        st.markdown(
                            f"""
                            <div style='background: #cb785c; color: white; padding: 12px; border-radius: 12px; margin-bottom: 8px; margin-left: 20%;'>
                                <div style='font-size: 14px;'>{msg["content"]}</div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    else:
                        # Only show assistant messages that are complete
                        # Display message with Material Icons
                        st.markdown(f"""
                        <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&icon_names=download,school" />
                        <div style='background: #f3f4f6; padding: 12px; border-radius: 12px; margin-bottom: 8px; margin-right: 20%; position: relative;'>
                            <div style='font-weight: 600; margin-bottom: 4px; display: flex;
                                        align-items: center; gap: 4px'>
                                <span class="material-symbols-outlined">school</span> TeachPal
                            </div>
                            <div style='font-size: 14px; color: #1f2937; padding-right: 40px;'>{msg['content']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Only show download button for completed messages (not during processing)
                        if not st.session_state.is_processing or idx < len(messages_to_display) - 1:
                            # Find the corresponding user question
                            user_question = None
                            if idx > 0 and st.session_state.chat_messages[idx - 1]["role"] == "user":
                                user_question = st.session_state.chat_messages[idx - 1]["content"]
                            
                            # Generate PDF only when button is clicked
                            try:
                                pdf_data = generate_response_pdf(msg['content'], user_question)
                                filename = f"TeachUp_Response_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{idx}.pdf"
                                
                                # Custom styled download button using Material Icons
                                st.markdown(f"""
                                <div class='download-btn-{idx}'></div>
                                """, unsafe_allow_html=True)
                                
                                st.download_button(
                                    label=":material/download:",
                                    data=pdf_data,
                                    file_name=filename,
                                    mime="application/pdf",
                                    key=f"download_pdf_{idx}",
                                )
                            except Exception as e:
                                # Silent fail - don't show error to user
                                pass
                
                # Show spinner while processing inside the chat container
                if st.session_state.is_processing:
                    with st.spinner("TeachPal is thinking..."):
                        # Generate response with FULL CONVERSATION HISTORY
                        response = generate_chat_response(
                            st.session_state.chat_messages,  # Pass entire chat history
                            language=st.session_state.get('language', 'en')
                        )
                        
                        # Add response to chat
                        st.session_state.chat_messages.append({
                            "role": "assistant",
                            "content": response
                        })
                        
                        st.session_state.usage_stats['questions_asked'] += 1
                        st.session_state.is_processing = False
                        st.rerun()

        # Chat input (disabled while processing)
        user_input = st.chat_input(f"{t('chatbar_placeholder')} ...",
                                   disabled=st.session_state.is_processing)
        if user_input:
            # Add user message immediately
            st.session_state.chat_messages.append({"role": "user", "content": user_input})
            st.session_state.is_processing = True
            st.rerun()