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
    },
    "dark": {
        "bg": "#0A1628", "surface": "#11223B", "surface2": "#172C4A",
        "text": "#E8EEF7", "muted": "#9AACC4", "border": "#24395A",
        "accent": "#4A9BFF", "accent_soft": "#1A3358",
        "hero_from": "#0F2A52", "hero_to": "#1E6FD9",
    },
}


def apply_theme(mode):
    t = THEMES[mode]
    css = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap');

:root {{
  --bg: {t['bg']}; --surface: {t['surface']}; --surface2: {t['surface2']};
  --text: {t['text']}; --muted: {t['muted']}; --border: {t['border']};
  --accent: {t['accent']}; --accent-soft: {t['accent_soft']};
  --hero-from: {t['hero_from']}; --hero-to: {t['hero_to']};
}}

html, body, .stApp, [class*="css"] {{
  font-family: 'IBM Plex Sans Arabic', sans-serif;
  direction: rtl; text-align: right;
}}
.stApp {{ background: var(--bg); color: var(--text); }}
[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ max-width: 1150px; padding-top: 1.5rem; }}
[data-testid="stSidebar"] {{ background: var(--surface); border-left: 1px solid var(--border); }}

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
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def card_grid(cards, kind):
    st.markdown(f'<div class="fz-grid fz-{kind}">' + "".join(cards) + "</div>", unsafe_allow_html=True)


def stat_card(icon, value, label):
    return (f'<div class="fz-card"><div class="fz-icon">{icon}</div>'
            f'<div class="fz-value">{value}</div><div class="fz-label">{label}</div></div>')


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
# Sidebar
# =========================================================
with st.sidebar:
    dark_mode = st.toggle("🌙 الوضع الليلي", key="dark_mode")
    st.divider()
    st.header("ملفك الشخصي")
    age = st.number_input("العمر", min_value=13, max_value=100, value=16)
    country = st.text_input("بلد الإقامة أو الجنسية", value="Libya")
    education = st.selectbox(
        "المرحلة التعليمية",
        ["Secondary school", "University student", "Graduate", "Other"]
    )
    interests = st.multiselect(
        "اهتماماتك",
        ["Scholarships", "Competitions", "Training", "Volunteering",
         "Leadership", "Technology", "Environment", "Languages"],
        default=["Competitions", "Technology"]
    )
    st.caption("لا تدخل عنوانك أو رقم هاتفك أو أي معلومات شخصية حساسة.")

apply_theme("dark" if dark_mode else "light")

# =========================================================
# Header
# =========================================================
st.markdown(
    '<div class="fz-brand"><div class="fz-logo">🎯</div><div>'
    '<div class="fz-name">Forsa AI</div>'
    '<div class="fz-tagline">اكتشف الفرص التي تناسب طموحك</div>'
    '</div></div>',
    unsafe_allow_html=True,
)
st.caption("نموذج أولي تجريبي — بيانات الفرص الحالية أمثلة توضيحية وليست فرصًا حقيقية.")

tabs = st.tabs([
    "🏠 الرئيسية",
    "🔎 اكتشاف الفرص",
    "📋 تحليل الأهلية",
    "📅 متابعة المواعيد",
    "💬 مساعد التقديم"
])

with tabs[0]:
    st.markdown(
        '<div class="fz-hero"><span class="fz-badge">نموذج أولي · Prototype</span>'
        '<h2>فرصك. مستقبلك. منصة واحدة.</h2>'
        '<p>Forsa AI يساعدك على اكتشاف المنح والمسابقات والبرامج التدريبية التي تناسبك، '
        'وفهم شروطها، ومتابعة مواعيدها في مكان واحد.</p></div>',
        unsafe_allow_html=True,
    )

    categories = 0
    if "category" in df.columns:
        categories = len([x for x in df["category"].astype(str).unique() if x.strip()])

    card_grid([
        stat_card("📚", len(df), "الفرص في قاعدة البيانات"),
        stat_card("🗂️", categories, "أنواع الفرص"),
        stat_card("⏳", count_upcoming(df), "مواعيد قادمة"),
        stat_card("⭐", len(interests), "اهتماماتك المختارة"),
    ], "stats")

    st.markdown("### ميزات المنصة")
    card_grid([
        feature_card("🔎", "اكتشاف الفرص", "منح ومسابقات وتدريب وتطوع وقيادة في مكان واحد."),
        feature_card("🤝", "المطابقة الذكية", "فرص تناسب اهتماماتك ومرحلتك التعليمية."),
        feature_card("📋", "تحليل الأهلية", "شرح واضح لمدى مطابقتك للشروط المسجلة."),
        feature_card("📅", "متابعة المواعيد", "تنظيم المواعيد النهائية وحساب الأيام المتبقية."),
        feature_card("💬", "مساعد التقديم", "إرشادات لفهم خطوات التقديم وتجهيز الطلب."),
    ], "features")

    st.info(
        "الخطوة الحالية: نختبر آلية المطابقة بشروط واضحة. "
        "سنضيف تحليلًا حقيقيًا بالذكاء الاصطناعي بعد تجهيز البيانات والتحقق منها."
    )


def check_opportunity(row):
    reasons = []
    unknowns = []
    eligible = True

    try:
        min_age = int(float(row.get("min_age", "")))
        max_age = int(float(row.get("max_age", "")))
        if not (min_age <= age <= max_age):
            eligible = False
            reasons.append(f"العمر المطلوب من {min_age} إلى {max_age}")
        else:
            reasons.append("العمر ضمن النطاق المحدد")
    except (ValueError, TypeError):
        unknowns.append("شرط العمر غير محدد")

    countries = str(row.get("countries", "")).strip()
    if countries and countries.lower() != "all":
        allowed = [x.strip().lower() for x in countries.split(";")]
        if country.strip().lower() not in allowed:
            eligible = False
            reasons.append("بلدك غير مدرج ضمن البلدان المذكورة")
        else:
            reasons.append("بلدك مدرج ضمن البلدان المذكورة")
    else:
        unknowns.append("نطاق البلدان يحتاج إلى مراجعة المصدر")

    required_education = str(row.get("education", "")).strip()
    if required_education and required_education.lower() != "any":
        allowed_education = [x.strip().lower() for x in required_education.split(";")]
        if education.lower() not in allowed_education:
            eligible = False
            reasons.append("المرحلة التعليمية لا تطابق الشرط المسجل")
        else:
            reasons.append("المرحلة التعليمية مطابقة")
    else:
        unknowns.append("شرط المرحلة التعليمية غير محدد")

    if eligible and unknowns:
        status = "يحتاج إلى تحقق"
    elif eligible:
        status = "مطابقة مبدئية"
    else:
        status = "لا يطابق الشروط المسجلة"

    return status, reasons, unknowns


with tabs[1]:
    st.markdown("### الفرص المتاحة في قاعدة البيانات")
    if df.empty:
        st.warning("لا توجد فرص مضافة بعد. أضف فرصًا موثقة إلى ملف opportunities.csv.")
    else:
        category_filter = st.multiselect(
            "تصفية حسب النوع",
            sorted([x for x in df["category"].astype(str).unique() if x])
        )
        shown = df.copy()
        if category_filter:
            shown = shown[shown["category"].isin(category_filter)]
        for _, row in shown.iterrows():
            with st.container(border=True):
                st.markdown(f"#### {row.get('title', 'فرصة بدون عنوان')}")
                st.write(row.get("description", ""))
                st.caption(f"النوع: {row.get('category', 'غير محدد')} | آخر تحقق: {row.get('verified_on', 'غير محدد')}")
                url = str(row.get("official_url", "")).strip()
                if url.startswith("https://") or url.startswith("http://"):
                    st.link_button("المصدر الرسمي", url)
                else:
                    st.caption("لم يُضف رابط رسمي بعد — لا تعتمد على هذه البطاقة للتقديم.")

with tabs[2]:
    st.markdown("### تحليل أولي لشروط الأهلية")
    if df.empty:
        st.info("أضف فرصًا إلى قاعدة البيانات لبدء تحليل الأهلية.")
    else:
        titles = df["title"].astype(str).tolist()
        selected_title = st.selectbox("اختر فرصة", titles)
        row = df[df["title"].astype(str) == selected_title].iloc[0]
        status, reasons, unknowns = check_opportunity(row)
        st.subheader(status)
        for reason in reasons:
            st.write("• " + reason)
        for item in unknowns:
            st.warning(item)
        st.caption(
            "هذا فحص آلي أولي اعتمادًا على البيانات المسجلة، وليس قرار قبول أو تأكيد أهلية. "
            "يجب مراجعة شروط الجهة المنظمة من المصدر الرسمي."
        )

with tabs[3]:
    st.markdown("### متابعة المواعيد النهائية")
    if df.empty or "deadline" not in df.columns:
        st.info("ستظهر المواعيد هنا بعد إضافة الفرص وتواريخها.")
    else:
        tracker = df[df["deadline"].astype(str).str.strip() != ""].copy()
        if tracker.empty:
            st.info("لا توجد مواعيد مسجلة بعد.")
        else:
            tracker["deadline_date"] = pd.to_datetime(tracker["deadline"], errors="coerce").dt.date
            tracker = tracker.sort_values("deadline_date", na_position="last")
            for _, row in tracker.iterrows():
                deadline = row["deadline_date"]
                if pd.isna(deadline):
                    label = "تاريخ غير صالح أو غير محدد"
                else:
                    days = (deadline - date.today()).days
                    label = "انتهى الموعد" if days < 0 else f"متبقي {days} يومًا"
                st.write(f"**{row['title']}** — {row['deadline']} — {label}")

with tabs[4]:
    st.markdown("### مساعد فهم خطوات التقديم")
    st.write(
        "اكتب سؤالك عن خطوات التقديم. في هذه النسخة التجريبية نقدم إرشادات عامة "
        "ولا ندّعي أن هناك اتصالًا بنموذج ذكاء اصطناعي حتى الآن."
    )
    question = st.text_area("ما الذي تريد فهمه؟", placeholder="مثلًا: كيف أجهز طلب التقديم؟")
    if st.button("اعرض إرشادات"):
        if not question.strip():
            st.warning("اكتب سؤالًا أولًا.")
        else:
            st.markdown("""
            **خطوات عامة للتحضير:**
            1. افتح المصدر الرسمي للفرصة واقرأ الشروط كاملة.
            2. تحقق من العمر والجنسية والمرحلة الدراسية والموعد النهائي.
            3. جهّز المستندات المطلوبة فقط.
            4. اكتب إجاباتك بنفسك وراجعها قبل الإرسال.
            5. لا تدفع رسومًا ولا تشارك بيانات حساسة إلا بعد التحقق من الجهة الرسمية.

            **سؤالك:** """ + question)

st.divider()
st.caption("Forsa AI — Prototype | تحقق دائمًا من المصدر الرسمي قبل التقديم.")