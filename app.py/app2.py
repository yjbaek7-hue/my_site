
import streamlit as st  # Streamlit 라이브러리 불러오기

st.set_page_config(page_title="백예준의 디지털 명함", page_icon="👋")  # 페이지 설정

st.title("👋 백예준의 디지털 명함")  # 메인 제목 표시

st.title("🙋")  # 프로필 이모지 표시

st.subheader("동아리 선배에게")  # 명함을 보여줄 대상 표시

st.divider()  # 구분선 표시

st.header("자유로움 속에서 안정감을 찾는 사람")  # 슬로건 표시

st.subheader("자기소개")  # 자기소개 소제목
st.write("안녕하세요! 저는 자유로운 삶을 추구하는 백예준입니다.")  # 첫 번째 소개
st.write("새로운 가능성을 탐색하면서도 안정적인 삶을 중요하게 생각합니다.")  # 두 번째 소개

st.divider()  # 구분선 표시

st.subheader("나의 성격")  # 성격 소제목
st.write("⚖️ 자유로움 · 안정 추구 · 현실적")  # 성격 키워드 표시

st.divider()  # 구분선 표시

st.subheader("나의 취미")  # 취미 소제목
st.write("⚽ 축구")  # 첫 번째 취미
st.write("🃏 포커")  # 두 번째 취미
st.write("🎮 게임")  # 세 번째 취미

st.divider()  # 구분선 표시

st.subheader("내가 좋아하는 영상")  # 영상 소제목
st.video("https://www.youtube.com/watch?v=buoMlAshKXQ")  # 리버풀 안필드의 기적 영상

st.divider()  # 마지막 구분선 표시

st.caption("백예준 | My Digital Business Card")  # 페이지 하단 문구
