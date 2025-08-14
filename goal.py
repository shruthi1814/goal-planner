import streamlit as st
import google.generativeai as genai

# 🌟 Set Gemini API Key
genai.configure(api_key="AIzaSyC5JtYxCFkC5QKZ40T2rB2Lt-Epaw5Md_Y ")  # 🔑 Replace this with your actual Gemini API key

# 🌈 Title
st.title("🌟 Gemini - Your Financial Goal Planner")

# 📥 User Inputs
income = st.number_input("💼 Monthly Income (₹)", min_value=0)
expenses = st.number_input("📉 Monthly Expenses (₹)", min_value=0)
goal_name = st.text_input("🎯 Goal Name (e.g., Buy a Bike)")
goal_amount = st.number_input("💰 Goal Amount (₹)", min_value=0)
goal_duration = st.number_input("⏳ Goal Duration (in months)", min_value=1)

# ✨ Submit Button
if st.button("Generate My Plan"):
    with st.spinner("Talking to Gemini..."):

        # 🌟 Refined Prompt for Gemini (with 200-word limit)
        prompt = f"""
        I am building a financial planner app. Here are the user details:
        - Monthly Income: ₹{income}
        - Monthly Expenses: ₹{expenses}
        - Goal: {goal_name}
        - Goal Amount: ₹{goal_amount}
        - Duration: {goal_duration} months

        Based on this, generate a concise and friendly financial plan within 200 words that includes:
        1. Whether the goal is achievable
        2. Recommended monthly savings
        3. One simple budget or savings tip
        4. One or two short investment suggestions
        5. A brief motivational message

        Keep the tone positive, inspiring, and easy to read. Use short sentences and bullet points if needed. Do not exceed 200 words.
        """

        # 🔮 Use Gemini Pro model
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)

        # 🪄 Show the result
        st.subheader("📊 Gemini's Advice:")
        st.markdown(response.text)

        # 💾 Add Download Button
        st.download_button(
            label="📥 Download Plan as Text",
            data=response.text,
            file_name="financial_plan.txt",
            mime="text/plain"
        )