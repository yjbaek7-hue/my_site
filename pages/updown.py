import streamlit as st
import random

# 페이지 기본 설정
st.set_page_config(page_title="UP & DOWN 게임", page_icon="🎯")

# 게임 제목과 소개
st.title("🎯 UP & DOWN 게임")
st.write("1부터 100까지의 숫자를 7번 안에 맞혀보세요!")

# 게임 초기화 함수
def reset_game():
    st.session_state.answer = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.game_over = False

# 처음 실행할 때 게임 초기화
if "answer" not in st.session_state:
    reset_game()

# 다시 하기 버튼
st.button("🔄 다시 하기", on_click=reset_game)

# 남은 기회 표시
remaining = 7 - st.session_state.attempts
st.metric("남은 기회", f"{remaining} / 7")

# 도전 횟수 진행률 표시
st.progress(st.session_state.attempts / 7)

# 숫자 입력
guess = st.number_input(
    "숫자를 입력하세요",
    min_value=1,
    max_value=100,
    value=50,
    step=1,
    disabled=st.session_state.game_over
)

# 확인 버튼
if st.button("확인", disabled=st.session_state.game_over):

    # 도전 횟수 증가
    st.session_state.attempts += 1

    # 입력한 숫자와 정답 비교
    if guess < st.session_state.answer:
        hint = "⬆️ UP"

    elif guess > st.session_state.answer:
        hint = "⬇️ DOWN"

    else:
        hint = "🎉 정답!"
        st.session_state.game_over = True
        st.balloons()

    # 입력한 숫자와 힌트를 기록
    st.session_state.history.append({
        "도전 횟수": st.session_state.attempts,
        "입력한 숫자": guess,
        "힌트": hint
    })

    # 7번의 기회를 모두 사용하면 게임 종료
    if st.session_state.attempts >= 7:
        st.session_state.game_over = True

    # 화면을 갱신하여 남은 기회 반영
    st.rerun()

# 가장 최근 힌트 표시
if st.session_state.history:

    last_hint = st.session_state.history[-1]["힌트"]

    st.header(last_hint)

# 게임 종료 결과 표시
if st.session_state.game_over:

    if st.session_state.history[-1]["힌트"] == "🎉 정답!":
        st.success(
            f"축하합니다! {st.session_state.attempts}번 만에 맞혔습니다!"
        )
    else:
        st.error(
            f"게임 오버! 정답은 {st.session_state.answer}였습니다."
        )

# 지금까지의 입력 기록 표시
st.subheader("📋 도전 기록")

if st.session_state.history:
    st.table(st.session_state.history)
else:
    st.info("아직 도전 기록이 없습니다.")