import html
import streamlit as st
import pandas as pd
from datetime import date
from pathlib import Path

st.set_page_config(page_title="Forsa AI", page_icon="🎯", layout="wide")

DATA_FILE = Path(__file__).parent / "opportunities.csv"

# =========================================================
# Design System — الألوان والهوية البصرية
# =========================================================
THEMES = {
    "light": {
        "bg": "#F4F7FB", "surface": "#FFFFFF", "surface2": "#EEF3FA",
        "text": "#0B1F3A", "muted": "#5B6B82", "border": "#DCE5F0",
        "accent": "#1E6FD9", "accent_soft": "#E3EEFC",
        "hero_from": "#0B2545", "hero_to": "#1E6FD9",
        "good": "#137A3E", "good_bg": "#E3F5EA", "warn": "#9A5B00", "warn_bg": "#FFF3D6",
        "bad": "#B42318", "bad_bg": "#FDE7E5", "neutral": "#5B6B82", "neutral_bg": "#EEF3FA",
    },
    "dark": {
        "bg": "#0A1628", "surface": "#11223B", "surface2": "#172C4A",
        "text": "#E8EEF7", "muted": "#9AACC4", "border": "#24395A",
        "accent": "#4A9BFF", "accent_soft": "#1A3358",
        "hero_from": "#0F2A52", "hero_to": "#1E6FD9",
        "good": "#5FD68E", "good_bg": "#123A2A", "warn": "#F5C451", "warn_bg": "#3D3115",
        "bad": "#FF8A80", "bad_bg": "#43201F", "neutral": "#9AACC4", "neutral_bg": "#1A2C47",
    },
}


# =========================================================
# Translations — English (default) + Arabic
# =========================================================
TEXT = {
    "en": {
        "language": "Language",
        "dark_mode": "🌙 Dark mode",
        "profile": "Your profile",
        "age": "Age",
        "country": "Country of residence or nationality",
        "education": "Education level",
        "interests": "Your interests",
        "privacy_note": "Don't enter your address, phone number, or any sensitive personal information.",
        "tagline": "Discover opportunities that match your ambition",
        "prototype_note": "Prototype — the current opportunities are illustrative examples, not real opportunities.",
        "tabs": ["🏠 Home", "📊 Dashboard", "🔎 Discover", "📋 Eligibility", "📅 Deadlines", "💬 Application Assistant"],
        "badge": "Prototype",
        "hero_title": "Your opportunities. Your future. One platform.",
        "hero_text": "Forsa AI helps you discover scholarships, competitions, and training programs that fit you, "
                     "understand their requirements, and track their deadlines — all in one place.",
        "stat_total": "Opportunities in database",
        "stat_categories": "Opportunity types",
        "stat_upcoming": "Upcoming deadlines",
        "stat_interests": "Selected interests",
        "features_title": "Platform features",
        "f1_t": "Opportunity Discovery", "f1_d": "Scholarships, competitions, training, volunteering, and leadership in one place.",
        "f2_t": "Smart Matching", "f2_d": "Opportunities that fit your interests and education level.",
        "f3_t": "Eligibility Analyzer", "f3_d": "A clear explanation of how you match the listed criteria.",
        "f4_t": "Deadline Tracker", "f4_d": "Organize deadlines and count the days remaining.",
        "f5_t": "Application Assistant", "f5_d": "Guidance to understand application steps and prepare your submission.",
        "current_step": "Current step: we are testing the matching logic with clear rules. "
                        "Real AI analysis will be added once the data is prepared and verified.",
        "dash_title": "Opportunities dashboard",
        "dash_intro": "An overview of all opportunities and how they match your profile.",
        "kpi_match": "Preliminary matches",
        "kpi_check": "Need verification",
        "kpi_soon": "Closing within 30 days",
        "kpi_expired": "Deadline passed",
        "filter_status": "Filter by your status",
        "chart_title": "Opportunities by type",
        "chart_count": "Opportunities",
        "table_title": "All opportunities",
        "col_title": "Opportunity", "col_type": "Type", "col_deadline": "Deadline",
        "col_days": "Days left", "col_status": "Your status",
        "no_results": "No opportunities match these filters.",
        "dash_note": "Statuses are based on your profile in the sidebar and the recorded data only.",
        "days_short": "{days} days left",
        "closes_today": "Closes today",
        "no_deadline": "No deadline listed",
        "criteria_title": "Criteria checked",
        "unknowns_title": "Verify at the official source",
        "legend_deadlines": "🔴 within 7 days · 🟡 within 30 days · 🟢 later · ⚪ passed or unknown",
        "discover_title": "Opportunities in the database",
        "no_data": "No opportunities added yet. Add verified opportunities to opportunities.csv.",
        "filter_category": "Filter by type",
        "untitled": "Untitled opportunity",
        "type": "Type", "verified": "Last verified", "unknown": "Not specified",
        "official_source": "Official source",
        "no_link": "No official link added yet — don't rely on this card to apply.",
        "elig_title": "Preliminary eligibility check",
        "elig_empty": "Add opportunities to the database to start the eligibility check.",
        "choose_opp": "Choose an opportunity",
        "age_range": "Required age: {min} to {max}",
        "age_ok": "Your age is within the required range",
        "age_unknown": "Age requirement not specified",
        "country_no": "Your country is not among the listed countries",
        "country_ok": "Your country is among the listed countries",
        "country_unknown": "Country scope needs to be checked at the source",
        "edu_no": "Your education level doesn't match the listed requirement",
        "edu_ok": "Your education level matches",
        "edu_unknown": "Education requirement not specified",
        "status_check": "Needs verification",
        "status_match": "Preliminary match",
        "status_no": "Does not match the listed criteria",
        "elig_disclaimer": "This is a preliminary automated check based on the recorded data — not an acceptance "
                           "decision or a confirmation of eligibility. Always review the organizer's official requirements.",
        "deadlines_title": "Deadline tracker",
        "deadlines_empty": "Deadlines will appear here once opportunities and dates are added.",
        "no_deadlines": "No deadlines recorded yet.",
        "invalid_date": "Invalid or missing date",
        "expired": "Deadline passed",
        "days_left": "{days} days left",
        "assist_title": "Application steps assistant",
        "assist_intro": "Ask a question about the application steps. In this prototype we provide general guidance "
                        "and do not claim to be connected to an AI model yet.",
        "assist_q": "What would you like to understand?",
        "assist_ph": "e.g. How do I prepare my application?",
        "assist_btn": "Show guidance",
        "assist_warn": "Please write a question first.",
        "assist_steps": """**General preparation steps:**
1. Open the opportunity's official source and read all the requirements.
2. Check age, nationality, education level, and the deadline.
3. Prepare only the required documents.
4. Write your answers yourself and review them before submitting.
5. Don't pay fees or share sensitive data until you've verified the official organizer.

**Your question:** """,
        "footer": "Forsa AI — Prototype | Always verify with the official source before applying.",
    },
    "ar": {
        "language": "اللغة",
        "dark_mode": "🌙 الوضع الليلي",
        "profile": "ملفك الشخصي",
        "age": "العمر",
        "country": "بلد الإقامة أو الجنسية",
        "education": "المرحلة التعليمية",
        "interests": "اهتماماتك",
        "privacy_note": "لا تدخل عنوانك أو رقم هاتفك أو أي معلومات شخصية حساسة.",
        "tagline": "اكتشف الفرص التي تناسب طموحك",
        "prototype_note": "نموذج أولي تجريبي — بيانات الفرص الحالية أمثلة توضيحية وليست فرصًا حقيقية.",
        "tabs": ["🏠 الرئيسية", "📊 لوحة التحكم", "🔎 اكتشاف الفرص", "📋 تحليل الأهلية", "📅 متابعة المواعيد", "💬 مساعد التقديم"],
        "badge": "نموذج أولي",
        "hero_title": "فرصك. مستقبلك. منصة واحدة.",
        "hero_text": "Forsa AI يساعدك على اكتشاف المنح والمسابقات والبرامج التدريبية التي تناسبك، "
                     "وفهم شروطها، ومتابعة مواعيدها في مكان واحد.",
        "stat_total": "الفرص في قاعدة البيانات",
        "stat_categories": "أنواع الفرص",
        "stat_upcoming": "مواعيد قادمة",
        "stat_interests": "اهتماماتك المختارة",
        "features_title": "ميزات المنصة",
        "f1_t": "اكتشاف الفرص", "f1_d": "منح ومسابقات وتدريب وتطوع وقيادة في مكان واحد.",
        "f2_t": "المطابقة الذكية", "f2_d": "فرص تناسب اهتماماتك ومرحلتك التعليمية.",
        "f3_t": "تحليل الأهلية", "f3_d": "شرح واضح لمدى مطابقتك للشروط المسجلة.",
        "f4_t": "متابعة المواعيد", "f4_d": "تنظيم المواعيد النهائية وحساب الأيام المتبقية.",
        "f5_t": "مساعد التقديم", "f5_d": "إرشادات لفهم خطوات التقديم وتجهيز الطلب.",
        "current_step": "الخطوة الحالية: نختبر آلية المطابقة بشروط واضحة. "
                        "سنضيف تحليلًا حقيقيًا بالذكاء الاصطناعي بعد تجهيز البيانات والتحقق منها.",
        "dash_title": "لوحة تحكم الفرص",
        "dash_intro": "نظرة شاملة على كل الفرص ومدى مطابقتها لملفك الشخصي.",
        "kpi_match": "مطابقات مبدئية",
        "kpi_check": "تحتاج إلى تحقق",
        "kpi_soon": "تنتهي خلال 30 يومًا",
        "kpi_expired": "انتهى موعدها",
        "filter_status": "تصفية حسب حالتك",
        "chart_title": "الفرص حسب النوع",
        "chart_count": "عدد الفرص",
        "table_title": "كل الفرص",
        "col_title": "الفرصة", "col_type": "النوع", "col_deadline": "الموعد النهائي",
        "col_days": "الأيام المتبقية", "col_status": "حالتك",
        "no_results": "لا توجد فرص تطابق هذه التصفية.",
        "dash_note": "الحالات مبنية فقط على ملفك الشخصي في الشريط الجانبي والبيانات المسجلة.",
        "days_short": "متبقي {days} يومًا",
        "closes_today": "ينتهي اليوم",
        "no_deadline": "لا يوجد موعد مسجل",
        "criteria_title": "الشروط التي تم فحصها",
        "unknowns_title": "تحقق منها في المصدر الرسمي",
        "legend_deadlines": "🔴 خلال 7 أيام · 🟡 خلال 30 يومًا · 🟢 لاحقًا · ⚪ منتهٍ أو غير محدد",
        "discover_title": "الفرص المتاحة في قاعدة البيانات",
        "no_data": "لا توجد فرص مضافة بعد. أضف فرصًا موثقة إلى ملف opportunities.csv.",
        "filter_category": "تصفية حسب النوع",
        "untitled": "فرصة بدون عنوان",
        "type": "النوع", "verified": "آخر تحقق", "unknown": "غير محدد",
        "official_source": "المصدر الرسمي",
        "no_link": "لم يُضف رابط رسمي بعد — لا تعتمد على هذه البطاقة للتقديم.",
        "elig_title": "تحليل أولي لشروط الأهلية",
        "elig_empty": "أضف فرصًا إلى قاعدة البيانات لبدء تحليل الأهلية.",
        "choose_opp": "اختر فرصة",
        "age_range": "العمر المطلوب من {min} إلى {max}",
        "age_ok": "العمر ضمن النطاق المحدد",
        "age_unknown": "شرط العمر غير محدد",
        "country_no": "بلدك غير مدرج ضمن البلدان المذكورة",
        "country_ok": "بلدك مدرج ضمن البلدان المذكورة",
        "country_unknown": "نطاق البلدان يحتاج إلى مراجعة المصدر",
        "edu_no": "المرحلة التعليمية لا تطابق الشرط المسجل",
        "edu_ok": "المرحلة التعليمية مطابقة",
        "edu_unknown": "شرط المرحلة التعليمية غير محدد",
        "status_check": "يحتاج إلى تحقق",
        "status_match": "مطابقة مبدئية",
        "status_no": "لا يطابق الشروط المسجلة",
        "elig_disclaimer": "هذا فحص آلي أولي اعتمادًا على البيانات المسجلة، وليس قرار قبول أو تأكيد أهلية. "
                           "يجب مراجعة شروط الجهة المنظمة من المصدر الرسمي.",
        "deadlines_title": "متابعة المواعيد النهائية",
        "deadlines_empty": "ستظهر المواعيد هنا بعد إضافة الفرص وتواريخها.",
        "no_deadlines": "لا توجد مواعيد مسجلة بعد.",
        "invalid_date": "تاريخ غير صالح أو غير محدد",
        "expired": "انتهى الموعد",
        "days_left": "متبقي {days} يومًا",
        "assist_title": "مساعد فهم خطوات التقديم",
        "assist_intro": "اكتب سؤالك عن خطوات التقديم. في هذه النسخة التجريبية نقدم إرشادات عامة "
                        "ولا ندّعي أن هناك اتصالًا بنموذج ذكاء اصطناعي حتى الآن.",
        "assist_q": "ما الذي تريد فهمه؟",
        "assist_ph": "مثلًا: كيف أجهز طلب التقديم؟",
        "assist_btn": "اعرض إرشادات",
        "assist_warn": "اكتب سؤالًا أولًا.",
        "assist_steps": """**خطوات عامة للتحضير:**
1. افتح المصدر الرسمي للفرصة واقرأ الشروط كاملة.
2. تحقق من العمر والجنسية والمرحلة الدراسية والموعد النهائي.
3. جهّز المستندات المطلوبة فقط.
4. اكتب إجاباتك بنفسك وراجعها قبل الإرسال.
5. لا تدفع رسومًا ولا تشارك بيانات حساسة إلا بعد التحقق من الجهة الرسمية.

**سؤالك:** """,
        "footer": "Forsa AI — نموذج أولي | تحقق دائمًا من المصدر الرسمي قبل التقديم.",
    },
}

# القيم تبقى بالإنجليزية في البيانات، والعرض فقط يُترجم
OPTION_LABELS_AR = {
    "Secondary school": "المرحلة الثانوية",
    "University student": "طالب جامعي",
    "Graduate": "خريج",
    "Other": "أخرى",
    "Scholarships": "منح دراسية",
    "Competitions": "مسابقات",
    "Training": "تدريب",
    "Volunteering": "تطوع",
    "Leadership": "قيادة",
    "Technology": "تقنية",
    "Environment": "بيئة",
    "Languages": "لغات",
}


def apply_theme(mode, lang):
    t = THEMES[mode]
    direction = "rtl" if lang == "ar" else "ltr"
    align = "right" if lang == "ar" else "left"
    css = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap');

:root {{
  --bg: {t['bg']}; --surface: {t['surface']}; --surface2: {t['surface2']};
  --text: {t['text']}; --muted: {t['muted']}; --border: {t['border']};
  --accent: {t['accent']}; --accent-soft: {t['accent_soft']};
  --hero-from: {t['hero_from']}; --hero-to: {t['hero_to']};
  --good: {t['good']}; --good-bg: {t['good_bg']}; --warn: {t['warn']}; --warn-bg: {t['warn_bg']};
  --bad: {t['bad']}; --bad-bg: {t['bad_bg']}; --neutral: {t['neutral']}; --neutral-bg: {t['neutral_bg']};
}}

html, body, .stApp, [class*="css"] {{
  font-family: 'Inter', 'IBM Plex Sans Arabic', sans-serif;
}}
.main, [data-testid="stSidebar"], [data-testid="stMain"] {{
  direction: {direction}; text-align: {align};
}}
.stApp {{ background: var(--bg); color: var(--text); }}
[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ max-width: 1150px; padding-top: 1.5rem; }}
[data-testid="stSidebar"] {{ background: var(--surface); border-right: 1px solid var(--border); }}

.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5,
.stApp p, .stApp li, .stApp label, .stMarkdown {{ color: var(--text); }}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{ color: var(--muted) !important; }}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{ gap: 6px; border-bottom: 1px solid var(--border); }}
.stTabs [data-baseweb="tab"] {{ color: var(--muted); border-radius: 10px 10px 0 0; padding: 8px 14px; }}
.stTabs [aria-selected="true"] {{ color: var(--accent) !important; background: var(--accent-soft); }}
.stTabs [data-baseweb="tab-highlight"] {{ background-color: var(--accent); }}

/* Cards (st.container(border=True)) */
[data-testid="stVerticalBlockBorderWrapper"] {{
  background: var(--surface); border-color: var(--border) !important; border-radius: 14px;
}}

/* Buttons */
.stButton > button, .stLinkButton > a {{
  background: var(--accent); color: #fff !important; border: none;
  border-radius: 10px; font-weight: 600;
}}
.stButton > button:hover, .stLinkButton > a:hover {{ filter: brightness(1.1); color: #fff !important; }}

/* Inputs */
[data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="select"] > div, .stTextArea textarea {{
  background: var(--surface2) !important; color: var(--text) !important; border-color: var(--border) !important;
}}
[data-baseweb="input"] input, .stNumberInput input {{ color: var(--text) !important; }}
[data-baseweb="tag"] {{ background: var(--accent) !important; }}
[data-baseweb="popover"] ul {{ background: var(--surface) !important; }}
[data-baseweb="popover"] li {{ color: var(--text) !important; }}

/* ---------- Forsa components ---------- */
.fz-brand {{ display: flex; align-items: center; gap: 14px; margin-bottom: 4px; }}
.fz-logo {{
  width: 52px; height: 52px; border-radius: 14px; display: flex; align-items: center; justify-content: center;
  font-size: 26px; background: linear-gradient(135deg, var(--hero-from), var(--hero-to));
}}
.fz-name {{ font-size: 1.6rem; font-weight: 700; color: var(--text); line-height: 1.2; }}
.fz-tagline {{ color: var(--muted); font-size: 0.95rem; }}

.fz-hero {{
  background: linear-gradient(135deg, var(--hero-from), var(--hero-to));
  border-radius: 20px; padding: 32px 28px; margin: 8px 0 22px 0;
}}
.fz-hero h2 {{ color: #fff !important; margin: 10px 0 8px 0; font-size: 1.8rem; }}
.fz-hero p {{ color: rgba(255,255,255,0.88) !important; margin: 0; max-width: 680px; }}
.fz-badge {{
  display: inline-block; background: rgba(255,255,255,0.16); color: #fff;
  padding: 4px 12px; border-radius: 999px; font-size: 0.8rem;
}}

.fz-grid {{ display: grid; gap: 14px; margin-bottom: 22px; }}
.fz-stats {{ grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }}
.fz-features {{ grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); }}

.fz-card {{
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 18px;
}}
.fz-icon {{ font-size: 1.5rem; }}
.fz-value {{ font-size: 1.9rem; font-weight: 700; color: var(--accent); margin-top: 4px; }}
.fz-label {{ color: var(--muted); font-size: 0.9rem; }}
.fz-title {{ font-weight: 600; color: var(--text); margin: 6px 0 4px 0; }}

/* Chips */
.fz-chips {{ display: flex; flex-wrap: wrap; gap: 6px; margin: 2px 0 10px 0; }}
.fz-chip {{
  display: inline-flex; align-items: center; gap: 4px; padding: 3px 10px;
  border-radius: 999px; font-size: 0.8rem; font-weight: 600; white-space: nowrap;
}}
.fz-chip.type {{ background: var(--accent-soft); color: var(--accent); }}
.fz-chip.good {{ background: var(--good-bg); color: var(--good); }}
.fz-chip.warn {{ background: var(--warn-bg); color: var(--warn); }}
.fz-chip.bad {{ background: var(--bad-bg); color: var(--bad); }}
.fz-chip.neutral {{ background: var(--neutral-bg); color: var(--neutral); }}
.fz-opp-title {{ font-size: 1.15rem; font-weight: 700; color: var(--text); margin-bottom: 6px; }}

/* Eligibility result */
.fz-result {{ border-radius: 16px; padding: 20px 22px; margin: 10px 0 16px 0; border: 1px solid var(--border); }}
.fz-result.good {{ background: var(--good-bg); border-color: var(--good); }}
.fz-result.warn {{ background: var(--warn-bg); border-color: var(--warn); }}
.fz-result.bad {{ background: var(--bad-bg); border-color: var(--bad); }}
.fz-result-head {{ font-size: 1.25rem; font-weight: 700; }}
.fz-result.good .fz-result-head {{ color: var(--good); }}
.fz-result.warn .fz-result-head {{ color: var(--warn); }}
.fz-result.bad .fz-result-head {{ color: var(--bad); }}
.fz-crit {{ display: flex; gap: 10px; align-items: flex-start; padding: 10px 0; border-top: 1px solid var(--border); color: var(--text); }}
.fz-crit:first-of-type {{ border-top: none; }}
.fz-crit-icon {{ font-weight: 700; width: 22px; text-align: center; flex-shrink: 0; }}
.fz-crit-icon.good {{ color: var(--good); }}
.fz-crit-icon.bad {{ color: var(--bad); }}
.fz-crit-icon.warn {{ color: var(--warn); }}
.fz-section-label {{ color: var(--muted); font-size: 0.85rem; font-weight: 600; margin: 4px 0 2px 0; }}

/* Deadline cards */
.fz-deadline {{
  display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
  padding: 14px 18px; margin-bottom: 10px; border-inline-start: 5px solid var(--neutral);
}}
.fz-deadline.bad {{ border-inline-start-color: var(--bad); }}
.fz-deadline.warn {{ border-inline-start-color: var(--warn); }}
.fz-deadline.good {{ border-inline-start-color: var(--good); }}
.fz-deadline-title {{ font-weight: 600; color: var(--text); }}
.fz-deadline-date {{ color: var(--muted); font-size: 0.85rem; margin-top: 2px; }}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def card_grid(cards, kind):
    st.markdown(f'<div class="fz-grid fz-{kind}">' + "".join(cards) + "</div>", unsafe_allow_html=True)


def stat_card(icon, value, label):
    return (f'<div class="fz-card"><div class="fz-icon">{icon}</div>'
            f'<div class="fz-value">{value}</div><div class="fz-label">{label}</div></div>')


def chip(text, kind):
    return f'<span class="fz-chip {kind}">{html.escape(str(text))}</span>'


def days_until(value):
    d = pd.to_datetime(value, errors="coerce")
    if pd.isna(d):
        return None
    return (d.date() - date.today()).days


def deadline_kind(days):
    """Color for a deadline: passed / within 7 days / within 30 days / later."""
    if days is None:
        return "neutral"
    if days < 0:
        return "neutral"
    if days <= 7:
        return "bad"
    if days <= 30:
        return "warn"
    return "good"


def feature_card(icon, title, desc):
    return (f'<div class="fz-card"><div class="fz-icon">{icon}</div>'
            f'<div class="fz-title">{title}</div><div class="fz-label">{desc}</div></div>')


# =========================================================
# Data
# =========================================================
@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE).fillna("")
    return pd.DataFrame(columns=[
        "title", "category", "description", "min_age", "max_age",
        "countries", "education", "deadline", "official_url", "verified_on"
    ])


def count_upcoming(data):
    if data.empty or "deadline" not in data.columns:
        return 0
    dates = pd.to_datetime(data["deadline"], errors="coerce").dt.date
    return int(sum(1 for d in dates if pd.notna(d) and d >= date.today()))


df = load_data()

# =========================================================
# Sidebar — language, theme, profile
# =========================================================
with st.sidebar:
    lang_choice = st.radio(
        "Language / اللغة", ["English", "العربية"],
        horizontal=True, key="lang_choice",
    )
    lang = "ar" if lang_choice == "العربية" else "en"
    T = TEXT[lang]

    def label(option):
        return OPTION_LABELS_AR.get(option, option) if lang == "ar" else option

    dark_mode = st.toggle(T["dark_mode"], key="dark_mode")
    st.divider()
    st.header(T["profile"])
    age = st.number_input(T["age"], min_value=13, max_value=100, value=16)
    country = st.text_input(T["country"], value="Libya")
    education = st.selectbox(
        T["education"],
        ["Secondary school", "University student", "Graduate", "Other"],
        format_func=label,
    )
    interests = st.multiselect(
        T["interests"],
        ["Scholarships", "Competitions", "Training", "Volunteering",
         "Leadership", "Technology", "Environment", "Languages"],
        default=["Competitions", "Technology"],
        format_func=label,
    )
    st.caption(T["privacy_note"])

apply_theme("dark" if dark_mode else "light", lang)

# =========================================================
# Header
# =========================================================
st.markdown(
    '<div class="fz-brand"><div class="fz-logo">🎯</div><div>'
    '<div class="fz-name">Forsa AI</div>'
    f'<div class="fz-tagline">{T["tagline"]}</div>'
    '</div></div>',
    unsafe_allow_html=True,
)
st.caption(T["prototype_note"])

tabs = st.tabs(T["tabs"])

with tabs[0]:
    st.markdown(
        f'<div class="fz-hero"><span class="fz-badge">{T["badge"]}</span>'
        f'<h2>{T["hero_title"]}</h2>'
        f'<p>{T["hero_text"]}</p></div>',
        unsafe_allow_html=True,
    )

    categories = 0
    if "category" in df.columns:
        categories = len([x for x in df["category"].astype(str).unique() if x.strip()])

    card_grid([
        stat_card("📚", len(df), T["stat_total"]),
        stat_card("🗂️", categories, T["stat_categories"]),
        stat_card("⏳", count_upcoming(df), T["stat_upcoming"]),
        stat_card("⭐", len(interests), T["stat_interests"]),
    ], "stats")

    st.markdown(f"### {T['features_title']}")
    card_grid([
        feature_card("🔎", T["f1_t"], T["f1_d"]),
        feature_card("🤝", T["f2_t"], T["f2_d"]),
        feature_card("📋", T["f3_t"], T["f3_d"]),
        feature_card("📅", T["f4_t"], T["f4_d"]),
        feature_card("💬", T["f5_t"], T["f5_d"]),
    ], "features")

    st.info(T["current_step"])


def check_opportunity(row):
    reasons = []
    unknowns = []
    eligible = True

    try:
        min_age = int(float(row.get("min_age", "")))
        max_age = int(float(row.get("max_age", "")))
        if not (min_age <= age <= max_age):
            eligible = False
            reasons.append((False, T["age_range"].format(min=min_age, max=max_age)))
        else:
            reasons.append((True, T["age_ok"]))
    except (ValueError, TypeError):
        unknowns.append(T["age_unknown"])

    countries = str(row.get("countries", "")).strip()
    if countries and countries.lower() != "all":
        allowed = [x.strip().lower() for x in countries.split(";")]
        if country.strip().lower() not in allowed:
            eligible = False
            reasons.append((False, T["country_no"]))
        else:
            reasons.append((True, T["country_ok"]))
    else:
        unknowns.append(T["country_unknown"])

    required_education = str(row.get("education", "")).strip()
    if required_education and required_education.lower() != "any":
        allowed_education = [x.strip().lower() for x in required_education.split(";")]
        if education.lower() not in allowed_education:
            eligible = False
            reasons.append((False, T["edu_no"]))
        else:
            reasons.append((True, T["edu_ok"]))
    else:
        unknowns.append(T["edu_unknown"])

    if eligible and unknowns:
        status = T["status_check"]
    elif eligible:
        status = T["status_match"]
    else:
        status = T["status_no"]

    return status, reasons, unknowns


with tabs[1]:
    st.markdown(f"### {T['dash_title']}")
    st.caption(T["dash_intro"])
    if df.empty:
        st.warning(T["no_data"])
    else:
        dash = df.copy()
        dash["status"] = [check_opportunity(r)[0] for _, r in dash.iterrows()]
        deadlines = pd.to_datetime(dash.get("deadline", ""), errors="coerce").dt.date
        dash["days_left"] = [(d - date.today()).days if pd.notna(d) else None for d in deadlines]
        dash["type_label"] = [label(str(c)) if str(c).strip() else T["unknown"] for c in dash["category"]]

        days = dash["days_left"].dropna()
        card_grid([
            stat_card("✅", int((dash["status"] == T["status_match"]).sum()), T["kpi_match"]),
            stat_card("🔍", int((dash["status"] == T["status_check"]).sum()), T["kpi_check"]),
            stat_card("⏰", int(((days >= 0) & (days <= 30)).sum()), T["kpi_soon"]),
            stat_card("⌛", int((days < 0).sum()), T["kpi_expired"]),
        ], "stats")

        f1, f2 = st.columns(2)
        type_filter = f1.multiselect(
            T["filter_category"],
            sorted([x for x in df["category"].astype(str).unique() if x]),
            format_func=label, key="dash_type_filter",
        )
        status_filter = f2.multiselect(
            T["filter_status"],
            [T["status_match"], T["status_check"], T["status_no"]],
            key="dash_status_filter",
        )
        view = dash
        if type_filter:
            view = view[view["category"].isin(type_filter)]
        if status_filter:
            view = view[view["status"].isin(status_filter)]

        if view.empty:
            st.info(T["no_results"])
        else:
            st.markdown(f"#### {T['chart_title']}")
            counts = view["type_label"].value_counts().rename_axis(T["col_type"]).reset_index(name=T["chart_count"])
            st.bar_chart(
                counts, x=T["col_type"], y=T["chart_count"],
                color=THEMES["dark" if dark_mode else "light"]["accent"],
                horizontal=True, height=max(160, 48 * len(counts)),
            )

            st.markdown(f"#### {T['table_title']}")
            table = view.sort_values("days_left", na_position="last")
            table = pd.DataFrame({
                T["col_title"]: table["title"],
                T["col_type"]: table["type_label"],
                T["col_deadline"]: table.get("deadline", ""),
                T["col_days"]: table["days_left"],
                T["col_status"]: table["status"],
            })
            st.dataframe(
                table, hide_index=True, use_container_width=True,
                column_config={T["col_days"]: st.column_config.NumberColumn(format="%d")},
            )
        st.caption(T["dash_note"])

def status_kind(status):
    return {T["status_match"]: "good", T["status_check"]: "warn"}.get(status, "bad")


def deadline_text(days):
    if days is None:
        return T["no_deadline"]
    if days < 0:
        return T["expired"]
    if days == 0:
        return T["closes_today"]
    return T["days_short"].format(days=days)


with tabs[2]:
    st.markdown(f"### {T['discover_title']}")
    if df.empty:
        st.warning(T["no_data"])
    else:
        category_filter = st.multiselect(
            T["filter_category"],
            sorted([x for x in df["category"].astype(str).unique() if x]),
            format_func=label,
        )
        shown = df.copy()
        if category_filter:
            shown = shown[shown["category"].isin(category_filter)]
        for _, row in shown.iterrows():
            status = check_opportunity(row)[0]
            days = days_until(row.get("deadline", ""))
            category = label(str(row.get("category") or T["unknown"]))
            title = html.escape(str(row.get("title") or T["untitled"]))
            with st.container(border=True):
                st.markdown(
                    f'<div class="fz-opp-title">{title}</div>'
                    '<div class="fz-chips">'
                    + chip(category, "type")
                    + chip(status, status_kind(status))
                    + chip("⏳ " + deadline_text(days), deadline_kind(days))
                    + "</div>",
                    unsafe_allow_html=True,
                )
                st.write(row.get("description", ""))
                verified = row.get("verified_on") or T["unknown"]
                st.caption(f"{T['verified']}: {verified}")
                url = str(row.get("official_url", "")).strip()
                if url.startswith("https://") or url.startswith("http://"):
                    st.link_button(T["official_source"], url)
                else:
                    st.caption(T["no_link"])

with tabs[3]:
    st.markdown(f"### {T['elig_title']}")
    if df.empty:
        st.info(T["elig_empty"])
    else:
        titles = df["title"].astype(str).tolist()
        selected_title = st.selectbox(T["choose_opp"], titles)
        row = df[df["title"].astype(str) == selected_title].iloc[0]
        status, reasons, unknowns = check_opportunity(row)
        kind = status_kind(status)
        icon = {"good": "✅", "warn": "🔍", "bad": "⛔"}[kind]

        items = "".join(
            f'<div class="fz-crit"><span class="fz-crit-icon {"good" if ok else "bad"}">{"✓" if ok else "✗"}</span>'
            f'<span>{html.escape(text)}</span></div>'
            for ok, text in reasons
        )
        unknown_items = "".join(
            f'<div class="fz-crit"><span class="fz-crit-icon warn">?</span><span>{html.escape(text)}</span></div>'
            for text in unknowns
        )
        body = f'<div class="fz-result {kind}"><div class="fz-result-head">{icon} {html.escape(status)}</div></div>'
        if items:
            body += f'<div class="fz-section-label">{T["criteria_title"]}</div><div class="fz-card">{items}</div>'
        if unknown_items:
            body += (f'<div class="fz-section-label" style="margin-top:14px">{T["unknowns_title"]}</div>'
                     f'<div class="fz-card">{unknown_items}</div>')
        st.markdown(body, unsafe_allow_html=True)
        st.caption(T["elig_disclaimer"])

with tabs[4]:
    st.markdown(f"### {T['deadlines_title']}")
    if df.empty or "deadline" not in df.columns:
        st.info(T["deadlines_empty"])
    else:
        tracker = df[df["deadline"].astype(str).str.strip() != ""].copy()
        if tracker.empty:
            st.info(T["no_deadlines"])
        else:
            tracker["days"] = [days_until(v) for v in tracker["deadline"]]
            # upcoming first (nearest on top), then passed, then invalid dates
            tracker["order"] = [
                (2, 0) if d is None else ((1, -d) if d < 0 else (0, d)) for d in tracker["days"]
            ]
            tracker = tracker.sort_values("order")
            st.caption(T["legend_deadlines"])
            cards = ""
            for _, row in tracker.iterrows():
                days = row["days"]
                days = None if pd.isna(days) else int(days)
                kind = deadline_kind(days)
                label_text = T["invalid_date"] if days is None else deadline_text(days)
                cards += (
                    f'<div class="fz-deadline {kind}"><div>'
                    f'<div class="fz-deadline-title">{html.escape(str(row["title"]))}</div>'
                    f'<div class="fz-deadline-date">📅 {html.escape(str(row["deadline"]))}</div>'
                    f'</div>{chip(label_text, kind)}</div>'
                )
            st.markdown(cards, unsafe_allow_html=True)

with tabs[5]:
    st.markdown(f"### {T['assist_title']}")
    st.write(T["assist_intro"])
    question = st.text_area(T["assist_q"], placeholder=T["assist_ph"])
    if st.button(T["assist_btn"]):
        if not question.strip():
            st.warning(T["assist_warn"])
        else:
            st.markdown(T["assist_steps"] + question)

st.divider()
st.caption(T["footer"])