import streamlit as st
import FinanceDataReader as fdr
import pandas as pd
import numpy as np
from prophet import Prophet
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
from bs4 import BeautifulSoup
from xgboost import XGBRegressor
from sklearn.ensemble import RandomForestRegressor

# --- [0. 보안 로직: MP7k9W2n] ---
def check_password():
    if "password_correct" not in st.session_state:
        st.session_state["password_correct"] = False
    if st.session_state["password_correct"]: return True

    st.set_page_config(page_title="🔒 ZERO-BUG Access", layout="centered")
    st.markdown("<style>.stApp { background-color: #ffffff; } h1 { text-align: center; font-weight: 900; }</style>", unsafe_allow_html=True)
    st.write("# 🏆 v22.2 AI 주식 도우미")
    st.subheader("ZERO-BUG : Eternal Mode")
    
    password = st.text_input("보안 코드를 입력하세요", type="password")
    if st.button("시스템 접속"):
        if password == "MP7k9W2n":
            st.session_state["password_correct"] = True
            st.rerun()
        else: st.error("보안 코드가 일치하지 않습니다.")
    return False

if not check_password(): st.stop()

# --- [1. 시스템 설정] ---
st.set_page_config(page_title="v22.2 The Eternal", layout="wide")
st.markdown("""
    <style>
    .stApp { background-color: #ffffff; color: #000000; font-family: 'Pretendard', sans-serif; }
    h1 { color: #000000; font-weight: 900; border-bottom: 5px solid #000000; padding-bottom: 10px; }
    .stMetric { background-color: #ffffff; border: 2px solid #000000; padding: 15px; box-shadow: 4px 4px 0px rgba(0,0,0,1); }
    .stButton>button { background-color: #000000; color: #ffffff; font-weight: 900; border-radius: 0; }
    [data-testid="stSidebar"] { background-color: #f8f9fa; border-right: 1px solid #000000; }
    </style>
    """, unsafe_allow_html=True)

# --- [2. 사이드바: 고성능 종목 변환기] ---
with st.sidebar:
    st.header("⚡ 종목 변환기")
    search_name = st.text_input("종목명 입력", key="side_search")
    if search_name:
        try:
            df_listing = fdr.StockListing('KRX')
            found = df_listing[df_listing['Name'].str.contains(search_name, na=False)]
            if not found.empty:
                for i in range(min(5, len(found))):
                    st.code(f"{found.iloc[i]['Name']}: {found.iloc[i]['Code']}")
            else: st.caption("검색 결과 없음")
        except: pass
    st.markdown("---")
    market_choice = st.radio("분석 시장", ["한국 (KRX)", "미국 (US)"])
    if st.button("로그아웃"):
        st.session_state["password_correct"] = False
        st.rerun()

# --- [3. 버그 제로 데이터 엔진] ---
def get_clean_data(symbol, market):
    start_date = (