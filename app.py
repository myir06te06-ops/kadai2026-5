import streamlit as st
import csv
import os
from datetime import datetime, date

FILE_NAME = "log.csv"

# ログ読み込み
def load_logs():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return list(csv.reader(f))

# 今日すでに入力済みか
def already_input(device_name):
    today = date.today().strftime("%Y-%m-%d")
    for r in load_logs():
        if r[0] == today and r[1] == device_name:
            return True
    return False

# ログ保存（今日の行を上書き）
def save_log(device_name, status):
    logs = load_logs()
    today_str = date.today().strftime("%Y-%m-%d")
    new_logs = []
    updated = False
    for r in logs:
        if r[0] == today_str and r[1] == device_name:
            new_logs.append([today_str, device_name, status, datetime.now().strftime("%Y-%m-%d %H:%M")])
            updated = True
        else:
            new_logs.append(r)
    if not updated:
        new_logs.append([today_str, device_name, status, datetime.now().strftime("%Y-%m-%d %H:%M")])
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(new_logs)

st.title("生活見守りアプリ")
device_name = st.text_input("端末名を入力してください（例：自分の名前）")

# 今日の入力状況
today_status = [r[2] for r in load_logs() if r[0] == date.today().strftime("%Y-%m-%d") and r[1] == device_name]
if today_status:
    st.info(f"今日の入力（この端末）：{today_status[0]}")

st.markdown("### 今日の体調を選んでください")

# ボタンのカラム
col1, col2, col3 = st.columns(3)

# ボタン用関数
def create_button(name, color="black"):
    style = f"font-size:28px; font-weight:bold; color:{color}; width:120px; height:60px"
    if col_map[name].button(name):
        if not device_name:
            st.error("端末名を入力してください")
        else:
            save_log(device_name, name)
            st.success(f"{device_name} さんの入力を保存しました")
            st.experimental_rerun()

col_map = {"元気": col1, "普通": col2, "不調": col3}

# ボタン作成
for status, color in zip(["元気","普通","不調"], ["black","black","red"]):
    create_button(status, color)

# 編集ボタン
if today_status:
    if st.button("今日の入力を修正する"):
        logs = load_logs()
        today_str = date.today().strftime("%Y-%m-%d")
