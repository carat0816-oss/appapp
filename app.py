import streamlit as st
import random

st.set_page_config(page_title="Streamlit デモ", page_icon="🎈")

st.title("🎈 Streamlit デモアプリ")
st.write("これは Streamlit で作ったサンプルアプリです。")

st.divider()

# --- 名前入力 ---
st.header("1. 挨拶")
name = st.text_input("あなたの名前を入力してください")
if name:
    st.success(f"こんにちは、**{name}** さん！")

st.divider()

# --- スライダー計算 ---
st.header("2. かんたん計算")
a = st.slider("数値 A", 0, 100, 10)
b = st.slider("数値 B", 0, 100, 20)
st.write(f"{a} + {b} = **{a + b}**")
st.write(f"{a} × {b} = **{a * b}**")

st.divider()

# --- サイコロ ---
st.header("3. サイコロを振る")
if st.button("🎲 振る！"):
    result = random.randint(1, 6)
    faces = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}
    st.metric("結果", faces[result], delta=f"{result} の目")
