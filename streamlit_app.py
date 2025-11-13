import streamlit as st
import pandas as pd
import numpy as np

# 페이지 설정
st.set_page_config(page_title="2026년 4대보험료율 조회", layout="wide")

st.title("💼 2026년 4대보험료율 조회")
st.write("2026년 기준 국민연금, 건강보험, 장기요양보험, 고용보험, 산재보험 보험료율을 확인하세요.")

st.divider()

# ========== 전체 요약 ==========
st.subheader("📋 2026년 4대보험료율 전체 요약")

summary_data = {
    "보험 종류": ["국민연금", "건강보험", "장기요양보험", "고용보험 (실업급여)", "고용보험 (고용안정)"],
    "보험료율": ["9.5%", "7.19%", "0.9448%", "0.9% (근로자, 사업주)", "0.25~0.85% (사업주만)"],
    "근로자 부담": ["4.75%", "3.595%", "0.4724%", "0.9%", "없음"],
    "사업장 부담": ["4.75%", "3.595%", "0.4724%", "0.9%", "0.25~0.85%"]
}

summary_df = pd.DataFrame(summary_data)
st.dataframe(summary_df, use_container_width=True, hide_index=True)

st.divider()

# ========== 네비게이션 ==========
page = st.selectbox("보험 종류를 선택하세요:", 
                    ["국민연금", "건강보험", "장기요양보험", "고용보험", "산재보험"])

# ========== 국민연금 ==========
if page == "국민연금":
    st.header("🏛️ 국민연금")
    st.markdown("""
    **2026년 국민연금료율**
    - **보험료율: 9.5%** (소득 대비)
    - **근로자 부담: 4.75%**
    - **사업장 부담: 4.75%**
    """)
    
    # 계산기
    st.subheader("💰 국민연금료 계산기")
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_income = st.number_input("월 소득 (원):", min_value=0, value=3000000, step=100000)
    
    with col2:
        st.write("")
    
    total_rate = 0.095
    worker_rate = 0.0475
    employer_rate = 0.0475
    
    total_fee = monthly_income * total_rate
    worker_fee = monthly_income * worker_rate
    employer_fee = monthly_income * employer_rate
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("근로자 부담금", f"₩{worker_fee:,.0f}")
    with col2:
        st.metric("사업장 부담금", f"₩{employer_fee:,.0f}")
    with col3:
        st.metric("총 부담금", f"₩{total_fee:,.0f}")
    
    st.success(f"💰 **월 총 보험료 부담금: ₩{total_fee:,.0f}**")

# ========== 건강보험 ==========
elif page == "건강보험":
    st.header("🏥 건강보험")
    st.markdown("""
    **2026년 건강보험료율**
    - **보험료율: 7.19%** (소득 대비)
    - **근로자 부담: 3.595%**
    - **사업장 부담: 3.595%**
    """)
    
    # 계산기
    st.subheader("💰 건강보험료 계산기")
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_income = st.number_input("월 소득 (원):", min_value=0, value=3000000, step=100000, key="health_income")
    
    with col2:
        st.write("")
    
    total_rate = 0.0719
    worker_rate = 0.03595
    employer_rate = 0.03595
    
    total_fee = monthly_income * total_rate
    worker_fee = monthly_income * worker_rate
    employer_fee = monthly_income * employer_rate
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("근로자 부담금", f"₩{worker_fee:,.0f}")
    with col2:
        st.metric("사업장 부담금", f"₩{employer_fee:,.0f}")
    with col3:
        st.metric("총 부담금", f"₩{total_fee:,.0f}")
    
    st.success(f"💰 **월 총 보험료 부담금: ₩{total_fee:,.0f}**")

# ========== 장기요양보험 ==========
elif page == "장기요양보험":
    st.header("🏥 장기요양보험")
    st.markdown("""
    **2026년 장기요양보험료율**
    - **보험료율: 소득 대비 0.9448%**
    - **근로자 부담: 0.4724%**
    - **사업장 부담: 0.4724%**
    
    ℹ️ 건강보험료를 기준으로 산정됩니다.
    """)
    
    # 계산기
    st.subheader("💰 장기요양보험료 계산기")
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_income = st.number_input("월 소득 (원):", min_value=0, value=3000000, step=100000, key="longterm_income")
    
    with col2:
        st.write("")
    
    total_rate = 0.009448
    worker_rate = 0.004724
    employer_rate = 0.004724
    
    total_fee = monthly_income * total_rate
    worker_fee = monthly_income * worker_rate
    employer_fee = monthly_income * employer_rate
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("근로자 부담금", f"₩{worker_fee:,.0f}")
    with col2:
        st.metric("사업장 부담금", f"₩{employer_fee:,.0f}")
    with col3:
        st.metric("총 부담금", f"₩{total_fee:,.0f}")
    
    st.success(f"💰 **월 총 보험료 부담금: ₩{total_fee:,.0f}**")

# ========== 고용보험 ==========
elif page == "고용보험":
    st.header("💼 고용보험")
    st.markdown("""
    **2026년 고용보험료율**
    
    고용보험은 **실업급여**와 **고용안정·직업능력개발사업**으로 구성됩니다.
    """)
    
    # 실업급여
    st.subheader("📌 실업급여 (근로자, 사업주 모두)")
    employment_insurance_df = pd.DataFrame({
        "구분": ["근로자", "사업주"],
        "보험료율": ["0.9%", "0.9%"]
    })
    st.dataframe(employment_insurance_df, use_container_width=True, hide_index=True)
    
    # 고용안정, 직업능력 개발사업
    st.subheader("📌 고용안정·직업능력개발사업 (사업주만 부담)")
    stable_employment_data = {
        "기업 규모": [
            "150인 미만 기업",
            "150인 이상 우선지원 대상기업",
            "150인 이상 ~ 1,000인 미만 기업",
            "1,000인 이상 기업 및 국가·지방자치단체"
        ],
        "사업주 보험료율": ["0.25%", "0.45%", "0.65%", "0.85%"]
    }
    stable_df = pd.DataFrame(stable_employment_data)
    st.dataframe(stable_df, use_container_width=True, hide_index=True)
    
    # 계산기
    st.subheader("💰 고용보험료 계산기")
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_income = st.number_input("월 소득 (원):", min_value=0, value=3000000, step=100000, key="employment_income")
    
    with col2:
        company_size = st.selectbox("회사 규모:", 
                                   ["150인 미만", "150인 이상 우선지원 대상", "150~1,000인 미만", "1,000인 이상"],
                                   key="company_size")
    
    # 사업주 부담률 설정
    stable_rates = {
        "150인 미만": 0.0025,
        "150인 이상 우선지원 대상": 0.0045,
        "150~1,000인 미만": 0.0065,
        "1,000인 이상": 0.0085
    }
    
    unemployment_rate = 0.009  # 근로자, 사업주 동일
    stable_rate = stable_rates[company_size]
    
    # 근로자 부담
    worker_fee = monthly_income * unemployment_rate
    
    # 사업주 부담
    employer_unemployment_fee = monthly_income * unemployment_rate
    employer_stable_fee = monthly_income * stable_rate
    employer_total_fee = employer_unemployment_fee + employer_stable_fee
    
    # 총 부담
    total_fee = worker_fee + employer_total_fee
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("근로자 부담금\n(실업급여)", f"₩{worker_fee:,.0f}")
    with col2:
        st.metric("사업주 부담금\n(실업급여)", f"₩{employer_unemployment_fee:,.0f}")
    with col3:
        st.metric("사업주 부담금\n(고용안정)", f"₩{employer_stable_fee:,.0f}")
    with col4:
        st.metric("총 부담금", f"₩{total_fee:,.0f}")
    
    st.success(f"💰 **월 총 보험료 부담금: ₩{total_fee:,.0f}**")

# ========== 산재보험 ==========
elif page == "산재보험":
    st.header("⚠️ 산재보험")
    st.markdown("""
    **2026년 산재보험료율**
    
    산재보험은 **사업장의 산업 분류에 따라 다른 보험료율**이 적용됩니다.
    
    - **근로자 부담: 없음** (전액 사업주 부담)
    - **사업주 부담: 사업장 분류별 보험료율적용**
    
    ℹ️ 산재보험료율은 사업장의 업종, 규모, 위험도 등에 따라 결정됩니다.
    """)
    
    # 산재보험료율 예시
    st.subheader("📊 산재보험료율 예시 (주요 업종)")
    industry_rates = {
        "업종": [
            "사무실 근무 (사무용·금융)",
            "소매·도매업",
            "음식·숙박업",
            "제조업 (경량)",
            "제조업 (중량)",
            "건설업",
            "광업",
            "운수업"
        ],
        "예상보험료율": [
            "0.6~0.8%",
            "0.8~1.2%",
            "1.2~1.5%",
            "1.5~2.0%",
            "2.0~2.8%",
            "2.8~3.5%",
            "3.5~5.0%",
            "2.0~3.0%"
        ]
    }
    industry_df = pd.DataFrame(industry_rates)
    st.dataframe(industry_df, use_container_width=True, hide_index=True)
    
    st.warning("""
    ⚠️ 위의 보험료율은 **참고용 예시**이며, 정확한 보험료율은 다음을 통해 확인하세요:
    - 근로복지공단 산재보험료율 조회 시스템
    - 회사의 산재보험 가입증명서
    - 보험료 징수기관의 공식 공지
    """)

st.info("""
💡 **참고사항:**
- 위의 보험료율은 2026년 기준입니다.
- 실제 보험료는 월 소득, 회사 규모, 사업장 분류 등에 따라 달라질 수 있습니다.
- 산재보험료율은 사업장의 업종 및 규모에 따라 별도로 적용됩니다.
- 정확한 정보는 각 보험 운영기관의 공식 웹사이트를 참고하세요.
""")

