import streamlit as st
import random

st.set_page_config(page_title="가위바위보 게임", page_icon="✊")

st.title("✊✋✌️ 가위바위보 게임")

# 선택지
choices = ["가위", "바위", "보"]

# 점수 초기화
if "win" not in st.session_state:
    st.session_state.win = 0
if "lose" not in st.session_state:
    st.session_state.lose = 0
if "draw" not in st.session_state:
    st.session_state.draw = 0

st.write("컴퓨터와 가위바위보를 해보세요!")

user_choice = st.radio("당신의 선택", choices)

if st.button("결과 보기"):
    computer_choice = random.choice(choices)

    st.write(f"🧑 당신: {user_choice}")
    st.write(f"💻 컴퓨터: {computer_choice}")

    # 결과 판정
    if user_choice == computer_choice:
        result = "무승부"
        st.session_state.draw += 1
        st.info("😐 무승부!")
    elif (
        (user_choice == "가위" and computer_choice == "보") or
        (user_choice == "바위" and computer_choice == "가위") or
        (user_choice == "보" and computer_choice == "바위")
    ):
        result = "승리"
        st.session_state.win += 1
        st.success("🎉 당신이 이겼습니다!")
    else:
        result = "패배"
        st.session_state.lose += 1
        st.error("💀 당신이 졌습니다!")

st.divider()

st.subheader("📊 점수판")
st.write(f"승리: {st.session_state.win}")
st.write(f"패배: {st.session_state.lose}")
st.write(f"무승부: {st.session_state.draw}")

if st.button("점수 초기화"):
    st.session_state.win = 0
    st.session_state.lose = 0
    st.session_state.draw = 0
    st.rerun()
