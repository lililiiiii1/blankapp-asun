import streamlit as st
import pandas as pd
import numpy as np

# ========== 텍스트 요소 ==========

st.title("🎈 My new app")  # [1] 페이지의 제목 - 가장 큰 헤더

st.header("Welcome to Streamlit")  # [2] 헤더 - 섹션별로 사용 가능

st.subheader("This is a subheader")  # [3] 서브헤더 - 헤더보다 작은 크기

st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)  # [4] 일반 텍스트와 마크다운 렌더링 - 가장 많이 사용되는 요소

st.text("This is plain text without markdown rendering")  # [5] 순수 텍스트 - 마크다운이 적용되지 않음

st.markdown("### Custom Markdown\nThis supports **bold**, *italic*, and `code`")  # [6] 마크다운 형식 지원

st.caption("This is a small caption text")  # [7] 작은 크기의 캡션 텍스트

# ========== 데이터 표시 요소 ==========

st.divider()  # [8] 구분선 - 섹션 분리

# 예제 데이터 생성
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'Salary': [50000, 60000, 75000, 55000]
})

st.dataframe(df)  # [9] 데이터프레임 표시 - 테이블 형식으로 표현

st.table(df)  # [10] 정적 테이블 표시 - 스크롤 불가

# ========== 입력 요소 ==========

name = st.text_input("What's your name?")  # [11] 텍스트 입력 필드

age = st.slider("How old are you?", min_value=0, max_value=100, value=25)  # [12] 슬라이더 - 범위 입력

option = st.selectbox("Choose an option:", ["Option 1", "Option 2", "Option 3"])  # [13] 드롭다운 선택 상자

multiselect = st.multiselect("Select multiple items:", ["Item A", "Item B", "Item C", "Item D"])  # [14] 다중 선택 상자

checkbox = st.checkbox("I agree to the terms")  # [15] 체크박스

radio = st.radio("Choose one:", ["Yes", "No", "Maybe"])  # [16] 라디오 버튼 - 단일 선택

number = st.number_input("Enter a number:", value=0)  # [17] 숫자 입력

date = st.date_input("Pick a date:")  # [18] 날짜 선택

time = st.time_input("Pick a time:")  # [19] 시간 선택

text_area = st.text_area("Enter your message:", height=100)  # [20] 여러 줄 텍스트 입력

# ========== 버튼 요소 ==========

if st.button("Click me!"):  # [21] 버튼 - 클릭 시 실행
    st.write("Button clicked!")

if st.download_button(label="Download CSV", data=df.to_csv(index=False), file_name="data.csv", mime="text/csv"):  # [22] 다운로드 버튼
    st.write("File downloaded!")

# ========== 정보 표시 요소 ==========

st.success("This is a success message!")  # [23] 성공 메시지 - 초록색

st.info("This is an info message.")  # [24] 정보 메시지 - 파란색

st.warning("This is a warning message!")  # [25] 경고 메시지 - 노란색

st.error("This is an error message!")  # [26] 에러 메시지 - 빨간색

# ========== 시각화 요소 ==========

st.line_chart(pd.DataFrame({'x': range(10), 'y': np.random.randn(10).cumsum()}))  # [27] 라인 차트

st.bar_chart(pd.DataFrame({'A': np.random.randn(10), 'B': np.random.randn(10)}))  # [28] 바 차트

st.area_chart(pd.DataFrame({'A': np.random.randn(20).cumsum(), 'B': np.random.randn(20).cumsum()}))  # [29] 에어리어 차트

# ========== 미디어 요소 ==========

st.image("https://streamlit.io/images/brand/streamlit-mark-color.png", width=200)  # [30] 이미지 표시

st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")  # [31] 오디오 플레이어

st.video("https://www.youtube.com/embed/dQw4w9WgXcQ")  # [32] 비디오 플레이어

# ========== 레이아웃 요소 ==========

col1, col2, col3 = st.columns(3)  # [33] 컬럼 분할 - 좌우 레이아웃

with col1:
    st.write("Column 1")

with col2:
    st.write("Column 2")

with col3:
    st.write("Column 3")

with st.expander("Click to expand"):  # [34] 확장 가능한 섹션 - 클릭하면 펼쳐짐
    st.write("This content is hidden until expanded!")

with st.container():  # [35] 컨테이너 - 요소들을 그룹화
    st.write("This is inside a container")

# ========== 진행 상황 표시 ==========

progress_bar = st.progress(0)  # [36] 프로그레스 바
for i in range(101):
    progress_bar.progress(i)

st.spinner("Loading...")  # [37] 로딩 스피너 - 작업 진행 중 표시

# ========== 사이드바 ==========

st.sidebar.header("Sidebar Menu")  # [38] 사이드바에 헤더 추가

sidebar_input = st.sidebar.text_input("Sidebar input")  # [39] 사이드바에 입력 요소 추가

sidebar_option = st.sidebar.selectbox("Sidebar select", ["A", "B", "C"])  # [40] 사이드바에 드롭다운 추가

