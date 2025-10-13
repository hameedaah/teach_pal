import streamlit as st
from core.lesson_generator import generate_lesson_plan 
from datetime import datetime
from data.translations import TRANSLATIONS
from utils.download_pdf_and_word import create_pdf, create_word

def t(key):
    """Get translated text"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def show_lesson_plan_ui():
    st.markdown(f"## {t('lesson_title')}")

    # Initialize state
    if "is_generating_lesson" not in st.session_state:
        st.session_state.is_generating_lesson = False
    if "generated_lesson" not in st.session_state:
        st.session_state.generated_lesson = None
    if "form_key" not in st.session_state:
        st.session_state.form_key = 0
    
    col_input, col_output = st.columns([1.2, 1.8])
    
    # LEFT COLUMN - Input Form
    with col_input:
        
        with st.form(key=f"lesson_form_{st.session_state.form_key}"):
            # Topic input
            topic = st.text_input(
                t('topic_label'),
                placeholder=t('topic_placeholder'),
                disabled=st.session_state.is_generating_lesson,
                help="Be specific about what you want to teach"
            )
            
            # Grade and Subject in one row
            col_grade, col_subject = st.columns(2)
            with col_grade:
                grade = st.selectbox(
                    t('grade_label'),
                    options=["JSS 1", "JSS 2", "JSS 3"],
                    disabled=st.session_state.is_generating_lesson,
                    help="Select the grade level"
                )
            with col_subject:
                subject = st.selectbox(
                    t('subject_label'),
                    options=[
                        "Arabic Language",
                        "Basic Science and Technology",
                        "Business Studies",
                        "Christian Religious Studies (CRS)",
                        "Culture and Creative Arts (CCA)",
                        "Digital Technologies",
                        "English Studies",
                        "French",
                        "Hausa Language",
                        "History",
                        "Igbo Language",
                        "Intermediate Science",
                        "Islamic Studies",
                        "Mathematics",
                        "National Values",
                        "Physical and Health Education",
                        "Pre-Vocational Studies",
                        "Social and Citizenship Studies",
                        "Yoruba Language"
                    ],
                    disabled=st.session_state.is_generating_lesson,
                    help="Select the subject for your lesson plan"
                )
            
            # Generate button
            submit_button = st.form_submit_button(
                "Generating..." if st.session_state.is_generating_lesson else 
                t('btn_generate'),
                disabled=st.session_state.is_generating_lesson,
                use_container_width=True,
                type="primary"
            )

            if submit_button and not st.session_state.is_generating_lesson:
                if not topic:
                    st.error(t('error_no_topic'))
                else:
                    st.session_state.is_generating_lesson = True
                    st.session_state.lesson_form_data = {
                        'topic': topic,
                        'grade': grade,
                        'subject': subject
                    }
                    st.rerun()
        

    # RIGHT COLUMN - Output
    with col_output:
        if st.session_state.generated_lesson:
            lesson = st.session_state.generated_lesson
            
            # Header with download buttons on the right
            _, _, _, _, header_col1, header_col2 = st.columns([1, 1, 1, 1, 1.5, 1.5])
            
            with header_col1:
                try:
                    pdf_bytes = create_pdf(lesson)
                    filename = f"lesson_plan_{lesson['topic'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf"
                    
                    st.download_button(
                        label=":material/download: PDF",
                        data=pdf_bytes,
                        file_name=filename,
                        mime="application/pdf",
                        use_container_width=True,
                    )
                except Exception as e:
                    st.error(f"PDF Error: {str(e)}")
            
            with header_col2:
                try:
                    word_bytes = create_word(lesson)
                    filename = f"lesson_plan_{lesson['topic'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.docx"
                    
                    st.download_button(
                        label=":material/download: Word",
                        data=word_bytes,
                        file_name=filename,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True,

                    )
                except Exception as e:
                    st.error(f"Word Error: {str(e)}")
            
            
            st.markdown("---")
            
            # Display lesson content
            st.markdown(lesson['content'])

        else:
            st.info(t('placeholder_message'))


    # Generate lesson plan (outside the form)
    if st.session_state.is_generating_lesson and 'lesson_form_data' in st.session_state:
        form_data = st.session_state.lesson_form_data
        
        try:
            # Show spinner in the output column
            with col_output:
                with st.spinner(t('generating')):
                    lesson_plan = generate_lesson_plan(
                        topic=form_data['topic'],
                        grade=form_data['grade'],
                        subject=form_data['subject'],
                        language=st.session_state.get('language', 'en')
                    )
                    
                    st.session_state.generated_lesson = {
                        'topic': form_data['topic'],
                        'grade': form_data['grade'],
                        'subject': form_data['subject'],
                        'content': lesson_plan,
                        'timestamp': datetime.now()
                    }
                    st.session_state.usage_stats['lessons_generated'] += 1
                    
                    # Increment form key to reset the form
                    st.session_state.form_key += 1
            
            # Success - re-enable form
            st.success(t('success_generated'))
            
        except Exception as e:
            # Error - re-enable form (don't clear on error)
            st.error(f"Error generating lesson plan: {str(e)}")
        
        finally:
            # Always re-enable the form after generation (success or error)
            st.session_state.is_generating_lesson = False
            if 'lesson_form_data' in st.session_state:
                del st.session_state.lesson_form_data
            st.rerun()