import streamlit as st
import pandas as pd
from datetime import date
from pathlib import Path

st.set_page_config(page_title="Forsa AI", page_icon="🎯", layout="wide")

DATA_FILE = Path(__file__).parent / "opportunities.csv"

st.markdown("""
<style>
.block-container {max-width: 1150px; padding-top: 1.5rem;}
html, body, [class*="css"] {direction: rtl; text-align: right;}
</style>
""", unsafe_allow_html=True)

st.title("🎯 Forsa AI")
st.subheader("اكتشف الفرص التي تناسب طموحك")
st.caption("نموذج أولي تجريبي — بيانات الفرص الحالية أمثلة توضيحية وليست فرصًا حقيقية.")

@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE).fillna("")
    return pd.DataFrame(columns=[
        "title", "category", "description", "min_age", "max_age",
        "countries", "education", "deadline", "official_url", "verified_on"
    ])

df = load_data()

with st.sidebar:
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

tabs = st.tabs([
    "🏠 الرئيسية",
    "🔎 اكتشاف الفرص",
    "📋 تحليل الأهلية",
    "📅 متابعة المواعيد",
    "💬 مساعد التقديم"
])

with tabs[0]:
    st.markdown("### مرحبًا بك في Forsa AI")
    st.write(
        "منصة تجريبية تساعد الطلاب والشباب على اكتشاف الفرص التعليمية "
        "والشبابية وفهم شروطها ومتابعة مواعيدها."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("الفرص في قاعدة البيانات", len(df))
    c2.metric("اهتماماتك المختارة", len(interests))
    c3.metric("ميزات النموذج", "5")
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
