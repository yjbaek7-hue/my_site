import streamlit as st
import random
from urllib.parse import quote
from datetime import datetime

# 페이지 기본 설정
st.set_page_config(
    page_title="저녁 뭐 먹지",
    page_icon="🍽️",
    layout="wide"
)

# 블랙 앤 화이트 디자인 설정
st.markdown("""
<style>
    .stApp {
        background-color: #121212;
        color: #F2F2F2;
    }

    [data-testid="stHeader"] {
        background-color: #121212;
    }

    .block-container {
        max-width: 1100px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, p, label {
        color: #F2F2F2 !important;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #1C1C1C;
        border-radius: 16px;
    }

    .stButton > button,
    .stLinkButton > a {
        background-color: #EDEDED !important;
        color: #121212 !important;
        border: none !important;
        border-radius: 8px;
        font-weight: 600;
        min-height: 45px;
    }

    .stButton > button:hover,
    .stLinkButton > a:hover {
        background-color: #BFBFBF !important;
        color: #121212 !important;
    }

    [data-baseweb="input"],
    [data-baseweb="select"] > div {
        background-color: #242424 !important;
        color: #FFFFFF !important;
    }

    [data-baseweb="tab-list"] {
        gap: 24px;
    }

    [data-baseweb="tab"] {
        color: #BFBFBF !important;
    }

    [aria-selected="true"] {
        color: #FFFFFF !important;
    }

    [data-baseweb="tab-highlight"] {
        background-color: #FFFFFF !important;
    }

    hr {
        border-color: #333333;
    }

</style>
""", unsafe_allow_html=True)

# 초기 메뉴와 가격 저장
if "menus" not in st.session_state:
    st.session_state.menus = {
        "한식": {"우순찌": 9000},
        "중식": {"마라탕": 12000},
        "양식": {
            "파스타": 15000,
            "햄버거": 8000
        },
        "분식": {"떡볶이": 5000}
    }

# 선택된 메뉴와 가격 저장
if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = None

if "selected_price" not in st.session_state:
    st.session_state.selected_price = None

# 추첨 기록 저장
if "history" not in st.session_state:
    st.session_state.history = []

# 앱 제목
st.title("DINNER SELECT")
st.write("오늘의 저녁 메뉴를 선택하세요.")
st.divider()

# 탭 만들기
tab1, tab2, tab3 = st.tabs([
    "메뉴 뽑기",
    "메뉴 관리",
    "추첨 기록"
])

# ----------------------------
# 첫 번째 탭: 메뉴 추천
# ----------------------------
with tab1:

    # 화면을 좌우 두 영역으로 분리
    left, right = st.columns([1, 1.5], gap="large")

    with left:

        st.subheader("추천 조건")

        # 음식 종류 선택
        category = st.selectbox(
            "음식 종류",
            ["전체", "한식", "중식", "양식", "분식"]
        )

        # 예산 입력
        budget = st.number_input(
            "식사 예산 (원)",
            min_value=0,
            value=15000,
            step=1000
        )

        # 종류별 메뉴 불러오기
        if category == "전체":

            candidates = {
                menu: price
                for items in st.session_state.menus.values()
                for menu, price in items.items()
            }

        else:
            candidates = st.session_state.menus[category].copy()

        # 예산 이하인 메뉴만 선택
        candidates = {
            menu: price
            for menu, price in candidates.items()
            if price <= budget
        }

        # 추천 가능한 메뉴 개수
        st.metric("추천 가능 메뉴", f"{len(candidates)}개")

        # 추천 가능한 메뉴가 없는 경우
        if not candidates:
            st.warning(
                "예산에 맞는 메뉴가 없습니다. "
                "예산이나 음식 종류를 변경해 주세요."
            )

        # 메뉴 뽑기 버튼
        if st.button(
            "메뉴 뽑기",
            use_container_width=True,
            disabled=not candidates
        ):

            # 직전에 뽑힌 메뉴 제외
            if len(candidates) > 1:
                candidates.pop(
                    st.session_state.selected_menu,
                    None
                )

            # 무작위 메뉴 선택
            menu = random.choice(list(candidates.keys()))
            price = candidates[menu]

            # 선택한 메뉴와 가격 저장
            st.session_state.selected_menu = menu
            st.session_state.selected_price = price

            # 추첨 기록 추가
            st.session_state.history.append({
                "시간": datetime.now().strftime("%H:%M:%S"),
                "메뉴": menu,
                "가격": f"{price:,}원",
                "예산": f"{budget:,}원"
            })

            # 풍선 효과
            st.balloons()

    # 오른쪽 영역: 추천 결과
    with right:

        st.subheader("오늘의 추천")

        with st.container(border=True):

            # 선택된 메뉴가 있는 경우
            if st.session_state.selected_menu is not None:

                menu = st.session_state.selected_menu
                price = st.session_state.selected_price

                st.title(menu)
                st.subheader(f"{price:,}원")

                # 이전 추천 결과와 현재 조건 비교
                if price > budget:
                    st.warning("이전 추천 메뉴가 현재 예산을 초과합니다.")
                elif category != "전체" and menu not in st.session_state.menus[category]:
                    st.info("이전 음식 종류에서 추천받은 메뉴입니다.")
                else:
                    st.metric("남는 예산", f"{budget - price:,}원")

                st.divider()

                # 네이버 지도 검색 주소 생성
                map_url = (
                    "https://map.naver.com/p/search/"
                    + quote(menu)
                )

                # 네이버 지도 버튼
                st.link_button(
                    "📍 네이버 지도에서 찾기",
                    map_url,
                    use_container_width=True
                )

            else:
                st.header("아직 선택된 메뉴가 없습니다.")
                st.write("왼쪽에서 조건을 설정하고 메뉴를 뽑아보세요.")

# ----------------------------
# 두 번째 탭: 메뉴 관리
# ----------------------------
with tab2:

    left, right = st.columns(2, gap="large")

    # 추천 가능 메뉴 목록
    with left:

        st.subheader("추천 가능 메뉴")

        for category, items in st.session_state.menus.items():

            with st.expander(category, expanded=True):

                for menu, price in items.items():
                    st.write(f"{menu} — {price:,}원")

    # 새로운 메뉴 추가
    with right:

        st.subheader("새로운 메뉴 추가")

        with st.form("add_menu_form"):

            new_category = st.selectbox(
                "음식 종류",
                ["한식", "중식", "양식", "분식"]
            )

            new_menu = st.text_input("메뉴 이름")

            new_price = st.number_input(
                "메뉴 가격 (원)",
                min_value=0,
                value=10000,
                step=500
            )

            submitted = st.form_submit_button(
                "메뉴 추가",
                use_container_width=True
            )

            if submitted:

                new_menu = new_menu.strip()

                # 이름을 작성하지 않은 경우
                if not new_menu:
                    st.warning("메뉴 이름을 입력해 주세요.")

                # 이미 등록된 메뉴인지 확인
                elif any(
                    new_menu in items
                    for items in st.session_state.menus.values()
                ):
                    st.warning("이미 등록된 메뉴입니다.")

                else:

                    # 메뉴와 가격 저장
                    st.session_state.menus[new_category][new_menu] = new_price

                    # 메뉴 목록 즉시 갱신
                    st.rerun()

# ----------------------------
# 세 번째 탭: 추첨 기록
# ----------------------------
with tab3:

    st.subheader("추첨 기록")

    # 전체 추첨 횟수 표시
    st.metric(
        "총 추첨 횟수",
        f"{len(st.session_state.history)}회"
    )

    # 기록이 있는 경우 표로 표시
    if st.session_state.history:

        st.dataframe(
            list(reversed(st.session_state.history)),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("아직 추첨 기록이 없습니다.")

    # 추첨 기록 삭제 버튼
    if st.button("추첨 기록 초기화"):
        st.session_state.history = []
        st.rerun()