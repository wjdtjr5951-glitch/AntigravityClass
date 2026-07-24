import streamlit as st
import random

# 페이지 기본 설정
st.set_page_config(
    page_title="🎯 UP & DOWN 숫자 맞추기 게임",
    page_icon="🎯",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 커스텀 CSS로 UI 스타일링 개선
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stAppHeader {
        background-color: transparent;
    }
    .welcome-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 24px;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .welcome-title {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .welcome-desc {
        font-size: 1.05rem;
        opacity: 0.95;
    }
    .metric-card {
        background-color: white;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid #e9ecef;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    </style>
""", unsafe_allow_html=True)

# 세션 상태 초기화 함수
def init_game():
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []
    st.session_state.feedback = None

# 최초 실행 시 세션 상태 초기화
if "secret_number" not in st.session_state:
    init_game()

if "best_score" not in st.session_state:
    st.session_state.best_score = None

# 헤더 & 웰컴 카드
st.markdown("""
    <div class="welcome-card">
        <div class="welcome-title">🎯 UP & DOWN 숫자 맞추기 게임</div>
        <div class="welcome-desc">
            컴퓨터가 생각한 <b>1부터 100 사이의 비밀 숫자</b>를 맞춰보세요!<br>
            💡 목표: <b>가장 적은 시도 횟수</b>로 정답을 맞추는 것입니다.
        </div>
    </div>
""", unsafe_allow_html=True)

# 대시보드 (기록 표시)
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="🔢 현재 시도 횟수",
        value=f"{st.session_state.attempts} 회"
    )

with col2:
    best_display = f"{st.session_state.best_score} 회" if st.session_state.best_score is not None else "기록 없음"
    st.metric(
        label="🏆 최고 기록 (최소 시도)",
        value=best_display
    )

st.divider()

# 게임 입력 폼
if not st.session_state.game_over:
    with st.form(key="guess_form", clear_on_submit=True):
        st.subheader("🎲 숫자를 추측해 보세요!")
        
        user_guess = st.number_input(
            label="1부터 100 사이의 정수를 입력하세요:",
            min_value=1,
            max_value=100,
            step=1,
            value=50,
            key="input_number"
        )
        
        submit_button = st.form_submit_button(label="🚀 정답 확인하기", use_container_width=True)

    if submit_button:
        st.session_state.attempts += 1
        guess = int(user_guess)
        
        if guess < st.session_state.secret_number:
            hint = f"📈 **UP!** ({guess}보다 더 큰 숫자입니다.)"
            st.session_state.feedback = ("up", hint)
            st.session_state.history.insert(0, {"guess": guess, "result": "UP 📈", "attempt": st.session_state.attempts})
        elif guess > st.session_state.secret_number:
            hint = f"📉 **DOWN!** ({guess}보다 더 작은 숫자입니다.)"
            st.session_state.feedback = ("down", hint)
            st.session_state.history.insert(0, {"guess": guess, "result": "DOWN 📉", "attempt": st.session_state.attempts})
        else:
            st.session_state.game_over = True
            st.session_state.history.insert(0, {"guess": guess, "result": "정답! 🎉", "attempt": st.session_state.attempts})
            
            # 최고 기록 갱신 체크
            is_new_record = False
            if st.session_state.best_score is None or st.session_state.attempts < st.session_state.best_score:
                st.session_state.best_score = st.session_state.attempts
                is_new_record = True
            
            st.session_state.feedback = ("correct", is_new_record)
            st.rerun()

# 피드백 출력
if st.session_state.feedback:
    status, msg = st.session_state.feedback
    if status == "up":
        st.warning(msg, icon="📈")
    elif status == "down":
        st.info(msg, icon="📉")
    elif status == "correct":
        st.balloons()
        st.success(f"🎉 **축하합니다! 정답입니다!** (정답: **{st.session_state.secret_number}**)", icon="🎊")
        st.info(f"📊 총 **{st.session_state.attempts}번** 만에 맞추셨습니다!")
        
        if msg:  # is_new_record가 True인 경우
            st.warning("🏆 **축하합니다! 최고 기록을 경신했습니다!**", icon="👑")

# 정답을 맞췄을 때 게임 재시작 옵션
if st.session_state.game_over:
    st.markdown("---")
    col_restart, _ = st.columns([1, 1])
    with col_restart:
        if st.button("🔄 다시 도전하기", use_container_width=True, type="primary"):
            init_game()
            st.rerun()

# 시도 기록 히스토리
if st.session_state.history:
    with st.expander("📜 지금까지 입력한 시도 기록 보기", expanded=True):
        for item in st.session_state.history:
            st.write(f"• **{item['attempt']}번째 시도**: `{item['guess']}` ➡️ {item['result']}")
