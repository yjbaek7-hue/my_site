
import streamlit as st

st.set_page_config(
    page_title="MONEYLOG",
    page_icon="💰",
    layout="wide"
)

if "records" not in st.session_state:
    st.session_state.records = []

st.title("💰 MONEYLOG")
st.write("나의 수입과 지출을 한눈에 관리하세요.")

st.sidebar.title("MONEYLOG")
menu = st.sidebar.radio(
    "메뉴",
    ["대시보드", "수입 등록", "지출 등록", "거래 내역"]
)

income = sum(
    r["금액"] for r in st.session_state.records
    if r["종류"] == "수입"
)

expense = sum(
    r["금액"] for r in st.session_state.records
    if r["종류"] == "지출"
)

balance = income - expense

if menu == "대시보드":

    st.header("나의 자산 현황")

    a, b, c = st.columns(3)

    a.metric("총 수입", f"{income:,}원")
    b.metric("총 지출", f"{expense:,}원")
    c.metric("현재 잔액", f"{balance:,}원")

    st.divider()

    st.subheader("최근 거래")

    if st.session_state.records:
        for r in reversed(st.session_state.records[-5:]):
            st.write(
                f'{r["날짜"]} | {r["종류"]} | '
                f'{r["내용"]} | {r["금액"]:,}원'
            )
    else:
        st.info("아직 거래 내역이 없습니다.")

    expenses = [
        r for r in st.session_state.records
        if r["종류"] == "지출"
    ]

    if expenses:
        st.subheader("카테고리별 소비")

        chart = {}

        for r in expenses:
            category = r["카테고리"]
            chart[category] = chart.get(category, 0) + r["금액"]

        st.bar_chart(chart)

elif menu == "수입 등록":

    st.header("💵 수입 등록")

    with st.form("income_form"):

        day = st.date_input("날짜")
        content = st.text_input("수입 내용")
        amount = st.number_input(
            "금액",
            min_value=0,
            step=1000
        )

        submit = st.form_submit_button("수입 저장")

    if submit:

        if content.strip() and amount > 0:

            st.session_state.records.append({
                "날짜": str(day),
                "종류": "수입",
                "내용": content,
                "카테고리": "수입",
                "금액": amount
            })

            st.success("수입이 등록되었습니다.")
        else:
            st.warning("내용과 금액을 입력하세요.")

elif menu == "지출 등록":

    st.header("💳 지출 등록")

    with st.form("expense_form"):

        day = st.date_input("날짜")
        content = st.text_input("지출 내용")

        category = st.selectbox(
            "카테고리",
            ["식비", "교통비", "쇼핑", "카페", "생활비", "문화생활", "기타"]
        )

        amount = st.number_input(
            "금액",
            min_value=0,
            step=1000
        )

        submit = st.form_submit_button("지출 저장")

    if submit:

        if content.strip() and amount > 0:

            st.session_state.records.append({
                "날짜": str(day),
                "종류": "지출",
                "내용": content,
                "카테고리": category,
                "금액": amount
            })

            st.success("지출이 등록되었습니다.")
        else:
            st.warning("내용과 금액을 입력하세요.")

elif menu == "거래 내역":

    st.header("📋 전체 거래 내역")

    if st.session_state.records:

        for i, r in enumerate(st.session_state.records):

            st.write(
                f'{i+1}. {r["날짜"]} | {r["종류"]} | '
                f'{r["내용"]} | {r["금액"]:,}원'
            )

            if st.button("삭제", key=f"delete_{i}"):
                st.session_state.records.pop(i)
                st.rerun()

        st.divider()

        if st.button("전체 거래 삭제"):
            st.session_state.records = []
            st.rerun()

    else:
        st.info("등록된 거래가 없습니다.")

st.divider()
st.caption("MONEYLOG | SMART MONEY MANAGEMENT")
