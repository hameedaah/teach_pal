def icon(name):
    return f":material/{name}:"

#  ==================== TRANSLATIONS ====================
TRANSLATIONS = {
    'en': {
        'app_name': f"{icon('school')} TeachPal",
        'tagline': 'AI-Powered Teaching Assistant for Educators',
        'language': 'Language',
        
        # Tabs
        'tab_home': f"{icon('home')} Home",
        'tab_lesson':  f"{icon('menu_book')} Lesson Planner",
        'tab_assessment': f"{icon('fact_check')} Quiz Builder",
  
        
        
        # Home page
        'welcome': 'What can I help you with today?',
        'quick_start': 'Quick Start',
        'btn_lesson': 'Create Lesson Plan',
        'btn_assessment': 'Generate Quiz',
        'btn_chat': 'Ask Question',
        'stats_subjects': 'Subjects',
        'your_activity': 'Your Activity',
        'quizzes_generated': 'Quizzes Generated',
        'lesson_plans_created': 'Lesson Plans Created',
        'intro_title': "Hi! I'm TeachPal, your teaching assistant!",
        'intro_text': "  I'm here to help you explain concepts, give activity ideas, lesson tips and provide digital skills support in areas like robotics, AI, entrepreneurship. How can I assist you today?",
        'suggestions': ["Explain the learning objectives for Primary 4 Mathematics",
                    "How do I introduce robotics concepts in JSS1?",
                    "Suggest activities for teaching entrepreneurship"],
        'chatbar_placeholder': "Ask TeachPal",

        # Lesson Planner
        'lesson_title': 'Lesson Plan Generator',
        'lesson_details': 'Lesson Details',
        'topic_label': 'What topic do you want to teach?',
        'topic_placeholder': 'e.g., Introduction to Fractions',
        'grade_label': 'Grade Level',
        'subject_label': 'Subject',
        'btn_generate': ' Generate Lesson Plan',
        'generating': 'Creating your lesson plan...',
        'download_pdf': 'Download PDF',
        'download_word': 'Download Word',
        'error_no_topic': 'Please enter a topic !',
        'success_generated': 'Generated successfully!',
        'placeholder_message': ' Fill in the lesson details on the left and click "Generate Lesson Plan"',
        
        # Assessment
        'assessment_title': 'Quiz Builder',
        'topics_label': 'Topics to Cover (one per line)',
        'topics_placeholder': 'Enter topics, one per line:\ne.g.,\nFractions\nDecimals\nPercentages',
        'num_questions': 'Number of Questions',
        'question_types': 'Question Types',
        'difficulty_level': 'Difficulty Level',
        'btn_generate_assessment': 'Generate Quiz',
        'generating_assessment': 'Creating your assessment...',
        'placeholder_message_assessment': ' Fill in the quiz details on the left and click "Generate Quiz"',
        
    },

    'ha': {
        'app_name': f"{icon('school')} TeachPal",
        'tagline': 'Mataimakin Koyarwa na AI don Sabon Tsarin Karatun Najeriya',
        'language': 'Harshe',
        
        'tab_home': f"{icon('home')} Gida",
        'tab_lesson': f"{icon('menu_book')} Tsarin Darasi",
        'tab_assessment': f"{icon('fact_check')} Ginin Gwaji",
        
        'welcome': 'Me zan iya taimaka muku a yau?',
        'quick_start': 'Farawa Da Sauri',
        'btn_lesson': 'Ƙirƙiri Tsarin Darasi',
        'btn_assessment': 'Gina Gwaji',
        'btn_chat': 'Yi Tambaya',
        'stats_subjects': 'Darussa',
        'your_activity': 'Ayyukanku',
        'quizzes_generated': 'Jarrabawar da aka Ƙirƙira',
        'lesson_plans_created': 'Shirye-shiryen Darasi da aka Ƙirƙira',
        'intro_title': "Sannu! Ni TeachPal ne, mataimakinka na koyarwa!",
        'intro_text': "Ina nan don in taimake ka bayyana ra'ayoyi, ba da shawarwarin ayyuka, shawarwarin darasi da tallafin ƙwarewar dijital a fannoni kamar robotics, AI, kasuwanci. Ta yaya zan iya taimaka maka yau?",
        'suggestions': ["Bayyana manufofin koyo na Firamare 4 Lissafi",
                        "Ta yaya zan gabatar da ra'ayoyin robotics a JSS1?",
                        "Ba da shawarwarin ayyuka don koyar da kasuwanci"],
        'chatbar_placeholder': "Tambaya TeachPal...",
        
        'lesson_title': 'Mai Ƙirƙirar Tsarin Darasi na',
        'lesson_details': 'Bayanin Darasi',
        'topic_label': 'Wane taken kuke son koyarwa?',
        'topic_placeholder': 'misali: Gabatarwar Juzu\'i',
        'grade_label': 'Matakin Aji',
        'subject_label': 'Darasi',
        'btn_generate': 'Ƙirƙiri Tsarin Darasi',
        'generating': 'Ina ƙirƙirar tsarin darasin ku...',
        'download_pdf': 'Zazzage PDF',
        'download_word': 'Zazzage Word',
        'error_no_topic': 'Da fatan za a shigar da taken!',
        'success_generated': 'An ƙirƙiri tsarin darasi!',
        'placeholder_message': 'Cika bayanin darasi a hagu kuma danna "Ƙirƙiri Tsarin Darasi"',
        
        'assessment_title': 'Mai Ginin Gwaji na AI',
        'topics_label': 'Batutuwan da za a rufe',
        'topics_placeholder': 'Shigar da batutuwa:\nmisali:\nJuzu\'i\nDigiri',
        'num_questions': 'Adadin Tambayoyi',
        'question_types': 'Nau\'in Tambayoyi',
        'difficulty_level': 'Matakin Wahala',
        'btn_generate_assessment': 'Gina Gwaji',
        'generating_assessment': 'Creating your assessment...',
        'placeholder_message_assessment': 'Cika bayanan jarrabawa a gefen hagu sannan danna "Ƙirƙiri Jarrabawa',
        
    },

    'yo': {
        'app_name': f"{icon('school')} TeachPal",
        'tagline': 'Olùrànlọ́wọ́ Ẹ̀kọ́ AI fún Ètò Ẹ̀kọ́ Tuntun ti Nàìjíríà',
        'language': 'Èdè',
        
        'tab_home': f"{icon('home')} Ilé",
        'tab_lesson': f"{icon('menu_book')} Ètò Ẹ̀kọ́",
        'tab_assessment': f"{icon('fact_check')} Ìdánwò",

        
        'welcome': 'Kí ni mo lè ṣe fún ọ lónìí?',
        'quick_start': 'Ìbẹ̀rẹ̀ Kíákíá',
        'btn_lesson': 'Ṣẹ̀dá Ètò Ẹ̀kọ́',
        'btn_assessment': 'Kọ́ Ìdánwò',
        'btn_chat': 'Béèrè Ìbéèrè',
        'stats_subjects': 'Àwọn Kọ́ọ̀sì',
        'your_activity': 'Iṣẹ́ Rẹ',
        'quizzes_generated': 'Àwọn Ìdánwò Tí A Ṣẹ̀dá',
        'lesson_plans_created': 'Àwọn Ètò Ẹ̀kọ́ Tí A Ṣẹ̀dá',
        'intro_title': "Báwo! Èmi ni TeachPal, olùrànlọ́wọ́ ìkọ́ni rẹ!",
        'intro_text': "Mo wà níbí láti ràn ọ́ lọ́wọ́ láti ṣàlàyé àwọn èrò, fún ọ ní àwọn ìmọ̀ràn iṣẹ́-ṣiṣe, àwọn ìmọ̀ràn ẹ̀kọ́ àti àtìlẹ́yìn ìmọ̀-ẹ̀rọ oníṣirò ní àwọn ẹ̀ka bíi robotics, AI, iṣòwò. Báwo ni mo ṣe lè ràn ọ́ lọ́wọ́ lónìí?",
        'suggestions': ["Ṣàlàyé àwọn ìlépa ẹ̀kọ́ fún Pùráímárì 4 Ìṣirò",
                        "Báwo ni mo ṣe lè ṣàfihàn àwọn èrò robotics ní JSS1?",
                        "Dábàá àwọn iṣẹ́-ṣiṣe fún kíkọ́ iṣòwò"],
        'chatbar_placeholder': "Béèrè lọ́wọ́ TeachPal...",

        
        'lesson_title': 'Olùpilẹ̀ṣẹ Ètò Ẹ̀kọ́',
        'lesson_details': 'Àlàyé Ẹ̀kọ́',
        'topic_label': 'Kókó wo ni o fẹ́ kọ́?',
        'topic_placeholder': 'bí àpẹrẹ: Ìfihàn sí Ìpín',
        'grade_label': 'Ipele Kíláàsì',
        'subject_label': 'Ẹ̀kọ́',
        'btn_generate': 'Ṣẹ̀dá Ètò Ẹ̀kọ́',
        'generating': 'Mo ń ṣẹ̀dá ètò ẹ̀kọ́ rẹ...',
        'download_pdf': 'Gba PDF Sílẹ̀',
        'download_word': 'Gba Word Sílẹ̀',
        'error_no_topic': 'Jọ̀wọ́ tẹ kókó kan sílẹ̀!',
        'success_generated': 'A ti ṣẹ̀dá ètò ẹ̀kọ́!',
        'placeholder_message': 'Kún àlàyé ẹ̀kọ́ ní apá òsì kí o sì tẹ "Ṣẹ̀dá Ètò Ẹ̀kọ́"',
        
        'assessment_title': 'Olùpilẹ̀ṣẹ Ìdánwò AI',
        'topics_label': 'Àwọn Kókó Láti Bò',
        'topics_placeholder': 'Tẹ àwọn kókó sílẹ̀:\nbí àpẹrẹ:\nÌpín\nÌdásílẹ̀',
        'num_questions': 'Iye Ìbéèrè',
        'question_types': 'Oríṣìí Ìbéèrè',
        'difficulty_level': 'Ipò Ìṣòro',
        'btn_generate_assessment': ' Ṣẹ̀dá Ìdánwò',
        'generating_assessment': 'Creating your assessment...',
        'placeholder_message_assessment': 'Kọ àwọn àlàyé ìdánwò sí apá òsì kí o sì tẹ "Ṣẹ̀dá Ìdánwò',
        
    },

    'ig': {
        'app_name': f"{icon('school')} TeachPal",
        'tagline': 'Onye Inyeaka Nkuzi AI maka Usoro Ọmụmụ Ọhụrụ nke Naịjirịa',
        'language': 'Asụsụ',
        
        'tab_home': f"{icon('home')} Ụlọ",
        'tab_lesson': f"{icon('menu_book')} Atụmatụ Nkuzi",
        'tab_assessment': f"{icon('fact_check')} Ule",
        
        'welcome': 'Gịnị ka m nwere ike inyere gị aka taa?',
        'quick_start': 'Mmalite Ngwa Ngwa',
        'btn_lesson': 'Mepụta Atụmatụ Nkuzi',
        'btn_assessment': 'Wuo Ule',
        'btn_chat': 'Jụọ Ajụjụ',
        'stats_subjects': 'Isiokwu',
        'your_activity': 'Ọrụ Gị',
        'quizzes_generated': 'Ajụjụ Ọnwụnwa E mepụtara',
        'lesson_plans_created': 'Atụmatụ Nkuzi E mepụtara',
        'intro_title': "Ndewo! Abụ m TeachPal, onye inyeaka nkuzi gị!",
        'intro_text': "Anọ m ebe a inyere gị aka ịkọwa echiche, inye echiche ọrụ, ndụmọdụ nkuzi na nkwado nka dijitalụ n'ihe dị ka robotics, AI, azụmahịa. Kedu ka m ga-esi nyere gị aka taa?",
        'suggestions': ["Kọwaa ebumnuche mmụta maka Praịmarị 4 Mgbakọ na Mwepụ",
                        "Kedu ka m ga-esi webata echiche robotics na JSS1?",
                        "Tụọ aro ọrụ maka izi azụmahịa"],
        'chatbar_placeholder': "Jụọ TeachPal...",
        

        'lesson_title': 'Onye Nrụpụta Atụmatụ Nkuzi',
        'lesson_details': 'Nkọwa Nkuzi',
        'topic_label': 'Kedu isiokwu ị chọrọ ịkụzi?',
        'topic_placeholder': 'dịka: Mmalite na Ntụpọ',
        'grade_label': 'Ọkwa Klaasị',
        'subject_label': 'Isiokwu',
        'btn_generate': 'Mepụta Atụmatụ Nkuzi',
        'generating': 'Na-emepụta atụmatụ nkuzi gị...',
        'download_pdf': 'Budata PDF',
        'download_word': 'Budata Word',
        'error_no_topic': 'Biko tinye isiokwu!',
        'success_generated': 'Emepụtara atụmatụ nkuzi!',
        'placeholder_message': 'Dejupụta nkọwa nkuzi n\'aka ekpe wee pịa "Mepụta Atụmatụ Nkuzi"',
        
        
        'assessment_title': 'Onye Nrụpụta Ule AI',
        'topics_label': 'Isiokwu Ị Ga-ekpuchi',
        'topics_placeholder': 'Tinye isiokwu:\ndịka:\nNtụpọ\nDezịmal',
        'num_questions': 'Ọnụ Ọgụgụ Ajụjụ',
        'question_types': 'Ụdị Ajụjụ',
        'difficulty_level': 'Ọkwa Isi Ike',
        'btn_generate_assessment': ' Mepụta Ule',
        'generating_assessment': 'Creating your assessment...',
        'placeholder_message_assessment': "Dejupụta nkọwa ajụjụ ọnwụnwa n'aka ekpe wee pịa Mepụta Ajụjụ Ọnwụnwa",

    }
}

