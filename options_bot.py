import streamlit as st
import pandas as pd
import plotly.express as px

# ۱. تنظیمات کلی صفحه (صفحه را پهن می‌کنیم تا از تمام فضا استفاده شود)
st.set_page_config(page_title="داشبورد آپشن", layout="wide")

# ۲. اضافه کردن یک عنوان با استایل زیبا
st.markdown("<h1 style='text-align: center; color: #4A90E2;'>📊 داشبورد تحلیل بازار آپشن</h1>", unsafe_allow_html=True)

# داده‌های تستی
def get_test_data():
    return pd.DataFrame({
        "نماد": ["ضخودرو-۱۴۰۵", "فولاد-۱۴۰۴", "ضشستا-۱۴۰۴", "ضفملی-۱۴۰۵"],
        "قیمت": [1500, 2200, 850, 3100],
        "اهرم": [4.2, 5.8, 3.1, 6.5]
    })

df = get_test_data()

# ۳. استفاده از سایدبار برای فیلتر (مرتب‌تر کردن محیط کار)
st.sidebar.header("تنظیمات فیلتر")
selected_symbol = st.sidebar.selectbox("نماد مورد نظر را انتخاب کنید:", ["همه"] + list(df["نماد"].unique()))

if selected_symbol != "همه":
    df = df[df["نماد"] == selected_symbol]

# ۴. استفاده از ستون‌ها برای چیدمان بهتر
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📋 لیست نمادها")
    # نمایش جدول بدون شماره ردیف اضافه
    st.dataframe(df, use_container_width=True, hide_index=True)

with col2:
    st.subheader("📈 نمودار قیمت")
    # ایجاد نمودار با رنگ‌بندی جذاب‌تر
    fig = px.bar(df, x='نماد', y='قیمت', color='اهرم', text='قیمت')
    fig.update_traces(textposition='outside') # نمایش عدد قیمت بالای هر ستون
    st.plotly_chart(fig, use_container_width=True)