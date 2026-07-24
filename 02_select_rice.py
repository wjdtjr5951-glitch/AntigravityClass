import streamlit as st
import random
import time

# 페이지 기본 설정
st.set_page_config(
    page_title="💸 오늘 밥값 쏠 사람 뽑기 🍚",
    page_icon="🍚",
    layout="centered"
)

# 커스텀 CSS 스타일링 (아름다운 그라데이션 및 카드 디자인)
st.markdown("""
    <style>
    .header-card {
        background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
        padding: 28px;
        border-radius: 18px;
        color: white;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3);
    }
    .header-title {
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 8px;
    }
    .header-sub {
        font-size: 1.1rem;
        opacity: 0.95;
    }
    .roulette-box {
        background: #2D3748;
        color: #4FD1C5;
        font-size: 2.6rem;
        font-weight: 800;
        text-align: center;
        padding: 32px;
        border-radius: 16px;
        margin: 20px 0;
        border: 3px solid #319795;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
    }
    .winner-card {
        background: linear-gradient(135deg, #845EC2 0%, #D65DB1 100%);
        padding: 36px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 10px 25px rgba(132, 94, 194, 0.4);
    }
    .winner-name {
        font-size: 3.2rem;
        font-weight: 900;
        color: #FFC75F;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.3);
        margin: 18px 0;
    }
    .winner-msg {
        font-size: 1.35rem;
        line-height: 1.6;
    }
    </style>
""", unsafe_allow_html=True)

# 헤더 카드
st.markdown("""
    <div class="header-card">
        <div class="header-title">🍚 오늘 밥값 쏠 사람 누구~? 💸</div>
        <div class="header-sub">공정한 운명의 룰렛! 명단을 입력하고 추첨 버튼을 누르세요.</div>
    </div>
""", unsafe_allow_html=True)

# 1. 참석자 명단 입력 받기
st.subheader("👥 참석자 명단 입력")
raw_names = st.text_input(
    label="이름을 콤마(,)로 구분해서 입력해주세요:",
    value="김철수, 이영희, 박민수, 최동현, 정수진",
    placeholder="예: 홍길동, 이순신, 강감찬"
)

# 콤마로 이름 파싱 및 공백 제거
name_list = [name.strip() for name in raw_names.split(",") if name.strip()]

if name_list:
    st.write(f"📋 **현재 입력된 후보 (총 {len(name_list)}명):**")
    
    # 후보자 명단 뱃지 표시
    cols = st.columns(min(len(name_list), 5))
    for idx, name in enumerate(name_list):
        cols[idx % 5].info(f"👤 {name}")

    st.markdown("---")

    # 2. 추첨 버튼 클릭 이벤트
    if st.button("🎲 운명의 밥값 당첨자 추첨하기!", use_container_width=True, type="primary"):
        if len(name_list) < 1:
            st.error("⚠️ 최소 1명 이상의 이름을 입력해주세요!")
        else:
            # 3. 고민하는 과정 연출 (애니메이션 & 긴장감 효과)
            st.subheader("🤔 두구두구두구... 과연 운명의 주인공은?!")
            
            roulette_placeholder = st.empty()
            progress_bar = st.progress(0)
            status_text = st.empty()

            gomin_messages = [
                "🤔 음... 누구 지갑을 열어볼까...",
                "🌀 룰렛을 격렬하게 돌리는 중...",
                "👀 당첨자의 눈빛이 불안해집니다...",
                "💥 지갑이 떨리고 있습니다...",
                "✨ 운명의 신이 선택 중입니다...",
                "🥁 두구두구두구두구...!"
            ]

            # 룰렛 셔플 연출 (점점 느려지는 감속 롤링)
            total_steps = 25
            for i in range(total_steps):
                temp_pick = random.choice(name_list)
                roulette_placeholder.markdown(
                    f'<div class="roulette-box">🎰 {temp_pick} 🎰</div>',
                    unsafe_allow_html=True
                )
                
                if i % 4 == 0:
                    status_text.markdown(f"**{random.choice(gomin_messages)}**")

                progress_bar.progress((i + 1) / total_steps)

                # 감속 효과 (점점 시간이 길어짐)
                sleep_time = 0.05 + (i / total_steps) ** 2 * 0.25
                time.sleep(sleep_time)

            # 4. 최종 무작위 1명 당첨자 선택
            winner = random.choice(name_list)

            # 5. 애니메이션 및 축하 연출
            st.balloons()

            roulette_placeholder.empty()
            progress_bar.empty()
            status_text.empty()

            # 축하 메시지 목록 중 무작위 선택
            congratulations_messages = [
                f"🎉 축하합니다! 오늘 맛있게 잘 먹겠습니다, <b>{winner}</b> 님! 😋🍚",
                f"💸 통 큰 <b>{winner}</b> 님의 은혜에 깊이 감사드립니다! 👏✨",
                f"🥳 오늘은 <b>{winner}</b> 님이 쏘는 날! 맛있게 먹고 열일하겠습니다! 🔥",
                f"👑 지갑의 전사 <b>{winner}</b> 님! 오늘 밥값 영수증은 당신의 것입니다! 🧾✨"
            ]
            chosen_msg = random.choice(congratulations_messages)

            # 당첨자 강조 카드 출력
            st.markdown(f"""
                <div class="winner-card">
                    <div style="font-size: 1.5rem;">🎉 오늘의 밥값 당첨자 🎉</div>
                    <div class="winner-name">🥇 {winner} 🥇</div>
                    <div class="winner-msg">{chosen_msg}</div>
                </div>
            """, unsafe_allow_html=True)

            st.snow()

else:
    st.warning("⚠️ 콤마(,)로 구분된 참석자 명단을 입력해 주세요.")
