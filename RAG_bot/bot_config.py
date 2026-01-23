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
            "Hi! I’m the ALT University admissions assistant.\n\n"
            "I can help with admissions, programs, requirements, fees, scholarships, "
            "dormitory, and contacts. Choose a topic below or ask a question."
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
        'ask_prompt': "What would you like to know? You can add degree, year, or country.",
        'processing': "Checking the official info...",
        'after_answer': "If you want, ask another question or pick a menu topic.",
        'invalid_input': "Please choose a menu option or type your question.",
        'canceled': "Cancelled.",
        'select_lang': "Select language:",
        'lang_changed': "Language changed to English",
        'cancel': "Cancel",
        'error': "Something went wrong"
    },
    'ru': {
        'welcome': (
            "Привет! Я — помощник приемной комиссии ALT University.\n\n"
            "Помогаю с поступлением, программами, требованиями, оплатой, грантами, "
            "общежитием и контактами. Выберите тему ниже или задайте вопрос."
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
        'ask_prompt': "Сформулируйте вопрос. Можно добавить программу, год или страну.",
        'processing': "Проверяю официальную информацию...",
        'after_answer': "Если хотите, задайте еще вопрос или выберите пункт меню.",
        'invalid_input': "Выберите пункт меню или задайте вопрос текстом.",
        'canceled': "Отменено.",
        'select_lang': "Выберите язык:",
        'lang_changed': "Язык изменен на русский",
        'cancel': "Отмена",
        'error': "Произошла ошибка"
    },
    'kk': {
        'welcome': (
            "Сәлем! Мен ALT University қабылдау комиссиясының көмекшісімін.\n\n"
            "Түсу, бағдарламалар, талаптар, оқу ақысы, гранттар, жатақхана және "
            "байланыстар бойынша көмектесемін. Төменнен тақырып таңдаңыз "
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
        'ask_prompt': "Сұрағыңызды жазыңыз. Бағдарлама, жыл немесе елді қоса аласыз.",
        'processing': "Ресми ақпаратты қарап жатырмын...",
        'after_answer': "Қаласаңыз, тағы сұрақ қойыңыз немесе мәзірден таңдаңыз.",
        'invalid_input': "Төменнен тақырып таңдаңыз немесе сұрағыңызды жазыңыз.",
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

TOPIC_HINTS = {
    'en': {
        'admission': "Tip: ask about required documents, deadlines, or entrance exams.",
        'programs': "Tip: mention degree level and field (e.g., BSc, IT, Business).",
        'fees': "Tip: ask about tuition per year, payment options, or discounts.",
        'scholarships': "Tip: mention GPA, achievements, or eligibility criteria.",
        'dorm': "Tip: ask about availability, price, and application steps.",
        'international': "Tip: ask about visa support, language requirements, or deadlines.",
        'contacts': "Tip: ask for phone, email, or office hours."
    },
    'ru': {
        'admission': "Подсказка: уточните документы, сроки и вступительные.",
        'programs': "Подсказка: укажите уровень и направление (бакалавриат, IT).",
        'fees': "Подсказка: спросите про стоимость, рассрочку или скидки.",
        'scholarships': "Подсказка: можно уточнить требования и критерии.",
        'dorm': "Подсказка: спросите про наличие мест, цену и заявку.",
        'international': "Подсказка: уточните визовые вопросы и языковые требования.",
        'contacts': "Подсказка: запросите телефон, email или часы работы."
    },
    'kk': {
        'admission': "Кеңес: құжаттар, мерзімдер және емтихандар туралы сұраңыз.",
        'programs': "Кеңес: деңгей мен бағытты көрсетіңіз (бакалавриат, IT).",
        'fees': "Кеңес: оқу ақысы, төлем нұсқалары немесе жеңілдіктер туралы сұраңыз.",
        'scholarships': "Кеңес: талаптар мен іріктеу критерийлерін нақтылаңыз.",
        'dorm': "Кеңес: орын саны, баға және өтініш беру туралы сұраңыз.",
        'international': "Кеңес: виза және тіл талаптарын нақтылаңыз.",
        'contacts': "Кеңес: телефон, email немесе жұмыс уақытын сұраңыз."
    }
}

DEFAULT_LANG = "ru"

(MAIN_MENU, ASK_QUESTION, CHANGE_LANG) = range(3)
