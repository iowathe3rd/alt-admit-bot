import logging
from dotenv import load_dotenv

# Initialize logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

LANGUAGES = {
    'en': {
        'welcome': (
            "Welcome! I am ALT University Admissions Assistant.\n\n"
            "I can help with admissions, programs, requirements, fees, scholarships, "
            "dormitory, and contacts. Use the buttons below or ask a question."
        ),
        'ask_btn': "Ask a question",
        'admission_btn': "Admission",
        'programs_btn': "Programs",
        'fees_btn': "Tuition & fees",
        'scholarships_btn': "Scholarships",
        'dorm_btn': "Dormitory",
        'international_btn': "International applicants",
        'contacts_btn': "Contacts",
        'lang_btn': "Change language",
        'ask_prompt': "Please type your question:",
        'processing': "Searching for the answer...",
        'after_answer': "You can ask another question or choose a menu option.",
        'invalid_input': "Please use the buttons below or type your question.",
        'canceled': "Canceled.",
        'select_lang': "Select language:",
        'lang_changed': "Language changed to English",
        'cancel': "Cancel",
        'error': "Error occurred"
    },
    'ru': {
        'welcome': (
            "Привет! Я — AI-помощник приемной комиссии ALT University.\n\n"
            "Помогаю с поступлением, программами, требованиями, оплатой, грантами, "
            "общежитием и контактами. Используйте кнопки ниже или задайте вопрос."
        ),
        'ask_btn': "Задать вопрос",
        'admission_btn': "Поступление",
        'programs_btn': "Программы",
        'fees_btn': "Стоимость обучения",
        'scholarships_btn': "Гранты и скидки",
        'dorm_btn': "Общежитие",
        'international_btn': "Иностранным абитуриентам",
        'contacts_btn': "Контакты",
        'lang_btn': "Изменить язык",
        'ask_prompt': "Пожалуйста, напишите ваш вопрос:",
        'processing': "Ищу ответ...",
        'after_answer': "Можете задать другой вопрос или выбрать пункт меню.",
        'invalid_input': "Используйте кнопки ниже или задайте вопрос текстом.",
        'canceled': "Отменено.",
        'select_lang': "Выберите язык:",
        'lang_changed': "Язык изменен на русский",
        'cancel': "Отмена",
        'error': "Произошла ошибка"
    },
    'kk': {
        'welcome': (
            "Сәлем! Мен ALT University қабылдау комиссиясының AI-көмекшісімін.\n\n"
            "Түсу, бағдарламалар, талаптар, оқу ақысы, гранттар, жатақхана және "
            "байланыстар бойынша көмектесемін. Төмендегі батырмаларды пайдаланыңыз "
            "немесе сұрақ қойыңыз."
        ),
        'ask_btn': "Сұрақ қою",
        'admission_btn': "Қабылдау",
        'programs_btn': "Бағдарламалар",
        'fees_btn': "Оқу ақысы",
        'scholarships_btn': "Гранттар мен жеңілдіктер",
        'dorm_btn': "Жатақхана",
        'international_btn': "Шетелдік талапкерлер",
        'contacts_btn': "Байланыс",
        'lang_btn': "Тілді өзгерту",
        'ask_prompt': "Сұрағыңызды жазыңыз:",
        'processing': "Жауап іздеп жатырмын...",
        'after_answer': "Тағы сұрақ қойыңыз немесе мәзірден таңдаңыз.",
        'invalid_input': "Төмендегі батырмаларды қолданыңыз немесе сұрағыңызды жазыңыз.",
        'canceled': "Болдырылмады.",
        'select_lang': "Тілді таңдаңыз:",
        'lang_changed': "Тіл қазақшаға ауыстырылды",
        'cancel': "Болдырмау",
        'error': "Қате орын алды"
    }
}

TOPIC_QUESTIONS = {
    'en': {
        'admission': "Tell me about ALT University admission: requirements, documents, and deadlines.",
        'programs': "What programs and fields of study are available at ALT University?",
        'fees': "What is the tuition fee and payment options at ALT University?",
        'scholarships': "What scholarships, grants, or discounts are available?",
        'dorm': "Is dormitory accommodation available and what are the conditions?",
        'international': "What are the admission requirements for international applicants?",
        'contacts': "How can I contact the ALT University admissions office?"
    },
    'ru': {
        'admission': "Расскажите про поступление в ALT University: требования, документы и сроки.",
        'programs': "Какие образовательные программы и направления есть в ALT University?",
        'fees': "Какова стоимость обучения и варианты оплаты в ALT University?",
        'scholarships': "Какие гранты, стипендии и скидки доступны?",
        'dorm': "Есть ли общежитие и условия проживания для студентов?",
        'international': "Условия поступления для иностранных абитуриентов.",
        'contacts': "Как связаться с приемной комиссией ALT University?"
    },
    'kk': {
        'admission': "ALT University-ге түсу талаптары, құжаттар және мерзімдер туралы айтып беріңіз.",
        'programs': "ALT University-де қандай білім беру бағдарламалары бар?",
        'fees': "Оқу ақысы және төлем нұсқалары қандай?",
        'scholarships': "Қандай гранттар, стипендиялар немесе жеңілдіктер бар?",
        'dorm': "Жатақхана бар ма, тұру шарттары қандай?",
        'international': "Шетелдік талапкерлерге арналған қабылдау талаптары қандай?",
        'contacts': "ALT University қабылдау комиссиясымен қалай байланысуға болады?"
    }
}

DEFAULT_LANG = "ru"

(MAIN_MENU, ASK_QUESTION, CHANGE_LANG) = range(3)
