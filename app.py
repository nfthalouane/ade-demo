import streamlit as st
from config import settings
from database import db
from modules import (ui, dashboard, customers, debts, payments, field_visits, meters, excel_import,
                     analytics, reports, correspondence, assistant, system)
from services import backup_service

st.set_page_config(page_title="ADE SMART OFFICE", page_icon="💧", layout="wide", initial_sidebar_state="auto")

@st.cache_resource
def boot():
    db.init_db()
    if settings.DEMO and not db.one("SELECT 1 FROM customers"):
        from services import demo_data
        demo_data.seed()
    backup_service.auto_daily()
    return True

boot()
ui.setup()
pages = [(dashboard, "لوحة القيادة", "dashboard"), (customers, "المشتركون", "group"), (debts, "الديون", "receipt_long"),
         (payments, "التحصيل", "payments"), (field_visits, "الزيارات الميدانية", "directions_walk"), (meters, "العدادات", "speed"),
         (excel_import, "استيراد Excel", "upload_file"), (analytics, "التحليل الذكي", "insights"), (reports, "التقارير", "description"),
         (correspondence, "المراسلات", "mail"), (assistant, "المساعد الذكي", "forum"), (system, "النسخ والإعدادات", "settings")]
nav = st.navigation([st.Page(m.page, title=t, icon=f":material/{i}:", url_path=m.__name__.split(".")[-1], default=m is dashboard)
                     for m, t, i in pages])
st.sidebar.markdown("## 💧 ADE SMART OFFICE\nفرع التغطية وتحصيل الديون")
nav.run()
