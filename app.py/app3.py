
import streamlit as st
from pathlib import Path

# 실제 폴더 경로
BASE_DIR = Path(__file__).resolve().parent.parent
PAGES_DIR = BASE_DIR / "pages"

# 페이지 등록
menu_page = st.Page(
    str(PAGES_DIR / "menu.py"),
    title="오늘 뭐 먹지?",
    icon="🍱"
)

updown_page = st.Page(
    str(PAGES_DIR / "updown.py"),
    title="업다운 게임",
    icon="🎮"
)

my_app_page = st.Page(
    str(PAGES_DIR / "my_app.py"),
    title="내 앱",
    icon="💻"
)

# 페이지 네비게이션 설정
pg = st.navigation(
    [menu_page, updown_page, my_app_page],
    position="hidden"
)

# 메인 명함 화면
st.set_page_config(
    page_title="백예준의 디지털 명함",
    page_icon="👋",
    layout="wide"
)

# 전체 디자인
st.markdown("""
<style>
.stApp {
    background-color: #10172A;
    color: #F4F2FF;
}

h1, h2, h3, p, span, label {
    color: #F4F2FF;
}

[data-testid="stSidebar"] {
    background-color: #1B2540;
}

strong {
    color: #B8A6FF;
}

hr {
    border-color: #B8A6FF;
}

.stButton button {
    background-color: #B8A6FF;
    color: #10172A;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 사이드바
with st.sidebar:
    st.title("🙋")
    st.header("백예준")
    st.write("동아리 선배에게")
    st.divider()
    st.write("자유로움과 안정감을 추구하는 사람")

    st.divider()
    st.subheader("📧 연락처")
    st.write("구글 메일: yjbaek7@gmail.com")
    st.write("네이버 메일: yjbaek77@naver.com")

# 메인 제목
st.title("👋 백예준의 디지털 명함")
st.caption("My Digital Business Card")
st.divider()

# 기존 2열 구성
col1, col2 = st.columns([2, 1])

with col1:
    st.header("자유로움 속에서 안정감을 찾는 사람")

    st.subheader("자기소개")
    st.write("안녕하세요! 저는 자유로운 삶을 추구하는 백예준입니다.")
    st.write("새로운 가능성을 탐색하면서도 안정적인 삶을 중요하게 생각합니다.")

    st.divider()

    st.subheader("나의 성격")
    st.write("⚖️ 자유로움 · 안정 추구 · 현실적")

    st.divider()

    st.subheader("나의 취미")
    st.write("⚽ 축구")
    st.write("🃏 포커")
    st.write("🎮 게임")

with col2:
    st.subheader("내가 좋아하는 영상")
    st.video("https://www.youtube.com/watch?v=buoMlAshKXQ")

# 내가 만든 앱
st.divider()
st.header("💻 내가 만든 앱")

app1, app2, app3 = st.columns(3)

with app1:
    with st.container(border=True):
        st.subheader("오늘 뭐 먹지?")
        st.write("점심 메뉴를 대신 골라 줍니다")
        st.page_link(menu_page, label="앱 열기")

with app2:
    with st.container(border=True):
        st.subheader("업다운 게임")
        st.write("7번 안에 숫자를 맞혀 보세요")
        st.page_link(updown_page, label="앱 열기")

with app3:
    with st.container(border=True):
        st.subheader("내 앱 이름")
        st.write("한 줄 설명")
        st.page_link(my_app_page, label="앱 열기")

# 내가 만든 영상
st.divider()
st.header("🎬 내가 만든 영상")

video_path = BASE_DIR / "my_video.mp4"

if video_path.is_file():
    st.video(str(video_path))
    st.write("AI(Google Flow)로 만든 영상입니다.")
else:
    st.info(f"영상 파일을 찾을 수 없습니다: {video_path}")

# 하단
st.divider()
st.caption("백예준 | My Digital Business Card")

st.divider()
st.subheader("오늘도 힘내세요! 🎉")

if st.button("🎈 응원 풍선 터뜨리기"):
    st.balloons()
    st.success("오늘도 멋진 하루 보내세요! 💜")

# 페이지 실행
pg.run()
