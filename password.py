# app_password.py
# -*- coding: utf-8 -*-
import streamlit as st
import re

st.set_page_config(page_title="Password Strength Checker", layout="wide")

st.title("🔒 Password Strength Checker")
st.write("This tool helps you evaluate the strength of your password and provides tips to improve it.")

# -----------------------------
# دالة لتقييم كلمة المرور
# -----------------------------
def check_password_strength(password):
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        tips.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        tips.append("Include numbers.")

    if re.search(r"[@$!%*?&#]", password):
        score += 1
    else:
        tips.append("Use special characters (@, $, %, etc.).")

    # النتيجة النهائية
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, tips

# -----------------------------
# واجهة المستخدم
# -----------------------------
password = st.text_input("🔑 Enter your password:", type="password")

if password:
    strength, tips = check_password_strength(password)

    st.subheader(f"Password Strength: **{strength}**")

    if tips:
        st.warning("Tips to improve your password:")
        for tip in tips:
            st.write(f"- {tip}")
    else:
        st.success("✅ Your password looks strong!")
