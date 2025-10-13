import streamlit as st
from core.quiz_generator import generate_assessment  
from datetime import datetime
from data.translations import TRANSLATIONS
from utils.download_pdf_and_word import create_pdf, create_word

def t(key):
    """Get translated text"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_assessment_ui():
    st.markdown(f"## {t('assessment_title')}")
    
    # Initialize state
    if "is_generating_assessment" not in st.session_state:
        st.session_state.is_generating_assessment = False
    if "generated_assessment" not in st.session_state:
        st.session_state.generated_assessment = None
    if "assessment_form_key" not in st.session_state:
        st.session_state.assessment_form_key = 0
    
    col_input, col_output = st.columns([1.2, 1.8])
    
    # LEFT COLUMN - Input Form
    with col_input:
        
        with st.form(key=f"assessment_form_{st.session_state.assessment_form_key}"):
            # Grade and Subject
            col_grade, col_subject = st.columns(2)
            with col_grade:
                assess_grade = st.selectbox(
                    t('grade_label'),
                    options=["JSS 1", "JSS 2", "JSS 3"],
                    disabled=st.session_state.is_generating_assessment,
                    help="Select the grade level"
                )
            with col_subject:
                assess_subject = st.selectbox(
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
                    disabled=st.session_state.is_generating_assessment,
                    help="Select the subject"
                )

            # Topics
            topics_text = st.text_area(
                t('topics_label'),
                placeholder=t('topics_placeholder'),
                height=100,
                disabled=st.session_state.is_generating_assessment,
                help="Enter topics, one per line"
            )
            
            # Number of questions
            num_questions = st.number_input(
                t('num_questions'),
                min_value=5,
                max_value=70,
                value=15,
                step=5,
                disabled=st.session_state.is_generating_assessment,
                help="Enter number of questions (5-70)"
            )
            
            # Question types
            question_types = st.multiselect(
                t('question_types'),
                options=["Multiple Choice", "True/False", "Short Answer", "Essay", "Practical"],
                default=["Multiple Choice", "Short Answer"],
                disabled=st.session_state.is_generating_assessment,
                help="Select question types to include"
            )
            
            # Difficulty
            difficulty = st.selectbox(
                t('difficulty_level'),
                options=["Easy", "Medium", "Hard"],
                index=1,
                disabled=st.session_state.is_generating_assessment,
                help="Select the difficulty level"
            )
                    
            
            # Generate button
            assess_submit = st.form_submit_button(
                "Generating..." if st.session_state.is_generating_assessment else t('btn_generate_assessment'),
                disabled=st.session_state.is_generating_assessment,
                use_container_width=True,
                type="primary"
            )
            
            if assess_submit and not st.session_state.is_generating_assessment:
                if not topics_text:
                    st.error(t('error_no_topic'))
                else:
                    st.session_state.is_generating_assessment = True
                    topics = [t.strip() for t in topics_text.split('\n') if t.strip()]
                    st.session_state.assessment_form_data = {
                        'topics': topics,
                        'num_questions': num_questions,
                        'question_types': question_types,
                        'grade': assess_grade,
                        'subject': assess_subject,
                        'difficulty': difficulty,
                    }
                    st.rerun()
    
    # RIGHT COLUMN - Output
    with col_output:
        if st.session_state.generated_assessment:
            assessment = st.session_state.generated_assessment
            
            # Header with download buttons on the right
            _, _, _, _, header_col1, header_col2 = st.columns([1, 1, 1, 1, 1.5, 1.5])
            
            with header_col1:
                try:
                    # Format assessment data to match the expected structure
                    assessment_data = {
                        'subject': assessment['subject'],
                        'grade': assessment['grade'],
                        'topic': f"{assessment['subject']} Assessment",  # Create a topic from subject
                        'content': assessment['content'],
                        'timestamp': assessment['timestamp']
                    }
                    
                    pdf_bytes = create_pdf(assessment_data)
                    filename = f"assessment_{assessment['subject'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf"
                    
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
                    # Format assessment data to match the expected structure
                    assessment_data = {
                        'subject': assessment['subject'],
                        'grade': assessment['grade'],
                        'topic': f"{assessment['subject']} Assessment",  # Create a topic from subject
                        'content': assessment['content'],
                        'timestamp': assessment['timestamp']
                    }
                    
                    word_bytes = create_word(assessment_data)
                    filename = f"assessment_{assessment['subject'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.docx"
                    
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
            
            # Display assessment content
            st.markdown(assessment['content'])
        
        else:
            st.info(t('placeholder_message'))
    
    # Generate assessment (outside the form)
    if st.session_state.is_generating_assessment and 'assessment_form_data' in st.session_state:
        form_data = st.session_state.assessment_form_data
        
        try:
            # Show spinner in the output column
            with col_output:
                with st.spinner(t('generating_assessment')):
                    assessment = generate_assessment(
                        topics=form_data['topics'],
                        num_questions=form_data['num_questions'],
                        question_types=form_data['question_types'],
                        grade=form_data['grade'],
                        subject=form_data['subject'],
                        difficulty=form_data['difficulty'],
                        language=st.session_state.get('language', 'en')
                    )
                    
                    st.session_state.generated_assessment = {
                        'grade': form_data['grade'],
                        'subject': form_data['subject'],
                        'content': assessment,
                        'timestamp': datetime.now()
                    }
                    st.session_state.usage_stats['assessments_generated'] += 1
                    
                    # Increment form key to reset the form
                    st.session_state.assessment_form_key += 1
            
            # Success - re-enable form
            st.success(t('success_generated'))
            
        except Exception as e:
            # Error - re-enable form (don't clear on error)
            st.error(f"Error generating assessment: {str(e)}")
        
        finally:
            # Always re-enable the form after generation (success or error)
            st.session_state.is_generating_assessment = False
            if 'assessment_form_data' in st.session_state:
                del st.session_state.assessment_form_data
            st.rerun()