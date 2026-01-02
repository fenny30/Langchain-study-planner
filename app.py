# import streamlit as st
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import PromptTemplate
# from dotenv import load_dotenv
# import os
# from datetime import datetime

# # ------------------------
# # Load environment variables
# # ------------------------ 
# load_dotenv()
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# # ------------------------
# # Streamlit setup
# # ------------------------
# st.set_page_config(
#     page_title="AI Student Planner",
#     page_icon="📘",
#     layout="centered"
# )

# st.title("📘 AI Student Planner")
# st.write("Plan your studies smartly using Gemini AI 🚀")

# # ------------------------
# # Inputs
# # ------------------------
# name = st.text_input("Your Name")
# subject = st.text_input("Subject / Course")
# hours = st.slider("Available Study Hours", 1, 12, 3)
# goal = st.text_area("Today's Goal")

# generate = st.button("Generate Study Plan")

# # ------------------------
# # Validate API Key
# # ------------------------
# if not GEMINI_API_KEY:
#     st.error("❌ GEMINI_API_KEY not found. Please add it to your .env file.")
#     st.stop()

# # ------------------------
# # Gemini Model
# # ------------------------
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     temperature=0.7,
#     api_key=GEMINI_API_KEY
# )

# # ------------------------
# # Prompt
# # ------------------------
# prompt = PromptTemplate.from_template("""
# You are an expert academic planner.

# Your goal is to create a realistic and achievable study plan.

# Student details:
# - Name: {name}
# - Subject: {subject}
# - Available hours: {hours}
# - Goal: {goal}

# Rules:
# 1. Create an hour-by-hour study plan.
# 2. Include breaks after every 45–60 minutes.
# 3. Keep tasks realistic and focused.
# 4. Provide exactly 3 productivity tips.
# 5. End with 1 short motivational sentence.

# Output format:
# 📘 Study Plan:
# 🧩 Tasks:
# 🧠 Productivity Tips:
# 🔥 Motivation:
# """)

# # ------------------------
# # Create Chain
# # ------------------------
# chain = prompt | llm

# # ------------------------
# # Generate & Save Output
# # ------------------------
# if generate:
#     if not name or not subject or not goal:
#         st.warning("⚠️ Please fill all fields.")
#     else:
#         with st.spinner("Creating your study plan..."):
#             try:
#                 response = chain.invoke({
#                     "name": name,
#                     "subject": subject,
#                     "hours": hours,
#                     "goal": goal
#                 })

#                 result_text = response.content

#                 # ------------------------
#                 # Save to TXT file
#                 # ------------------------
#                 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#                 filename = f"study_plan_{name.replace(' ', '_')}_{timestamp}.txt"

#                 with open(filename, "w", encoding="utf-8") as file:
#                     file.write(f"Student Name: {name}\n")
#                     file.write(f"Subject: {subject}\n")
#                     file.write(f"Study Hours: {hours}\n")
#                     file.write(f"Goal: {goal}\n\n")
#                     file.write(result_text)

#                 # ------------------------
#                 # Display Output
#                 # ------------------------
#                 st.success("✅ Study Plan Generated & Saved Successfully!")
#                 st.markdown(result_text)

#                 st.info(f"📁 Saved as: `{filename}`")

#             except Exception as e:
#                 st.error("❌ Something went wrong.")
#                 st.code(str(e))

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from datetime import datetime

# ------------------------
# Load environment variables
# ------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ------------------------
# Streamlit Page Setup
# ------------------------
st.set_page_config(
    page_title="AI Student Planner",
    page_icon="📘",
    layout="centered"
)

st.title("📘 AI Student Planner")
st.write("Plan your studies smartly using Gemini AI 🚀")

# ------------------------
# Input Fields
# ------------------------
name = st.text_input("Your Name")
subject = st.text_input("Subject / Course")
hours = st.slider("Available Study Hours", 1, 12, 3)
goal = st.text_area("Today's Goal")

generate = st.button("Generate Study Plan")

# ------------------------
# API Key Validation
# ------------------------
if not GEMINI_API_KEY:
    st.error("❌ GEMINI_API_KEY not found. Please add it to your .env file.")
    st.stop()

# ------------------------
# Gemini Model
# ------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    api_key=GEMINI_API_KEY
)

# ------------------------
# Prompt Template
# ------------------------
prompt = PromptTemplate.from_template("""
You are an expert academic planner.

Your goal is to create a realistic and achievable study plan.

Rules:
1. Create an hour-by-hour study plan.
2. Include breaks after every 45–60 minutes.
3. Keep tasks realistic and focused.
4. Provide exactly 3 productivity tips.
5. End with 1 short motivational sentence.

Output format (STRICT):

📘 Student details:
- Name: {name}
- Subject: {subject}
- Available hours: {hours}
- Goal: {goal}

📘 Study Plan:
- Hour 1:
- Hour 2:

🧩 Tasks:
- Task 1:
- Task 2:

🧠 Productivity Tips:
- Tip 1
- Tip 2
- Tip 3

🔥 Motivation:
"Short motivational sentence."
""")

# ------------------------
# Create Chain
# ------------------------
chain = prompt | llm

# ------------------------
# Generate & Save Output
# ------------------------
if generate:
    if not name or not subject or not goal:
        st.warning("⚠️ Please fill all fields.")
    else:
        with st.spinner("Creating your personalized study plan..."):
            try:
                response = chain.invoke({
                    "name": name,
                    "subject": subject,
                    "hours": hours,
                    "goal": goal
                })

                result_text = response.content

                # ------------------------
                # Save to TXT file
                # ------------------------
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                safe_name = name.replace(" ", "_")
                filename = f"study_plan_{safe_name}_{timestamp}.txt"

                with open(filename, "w", encoding="utf-8") as file:
                    file.write(f"Student Name: {name}\n")
                    file.write(f"Subject: {subject}\n")
                    file.write(f"Study Hours: {hours}\n")
                    file.write(f"Goal: {goal}\n\n")
                    file.write(result_text)

                # ------------------------
                # Display Output
                # ------------------------
                st.success("✅ Study Plan Generated Successfully!")

                st.subheader("📘 Your Personalized Study Plan")
                st.markdown("---")
                st.markdown(result_text)
                st.markdown("---")

                st.download_button(
                    label="📥 Download Study Plan",
                    data=result_text,
                    file_name=filename,
                    mime="text/plain"
                )

                st.info(f"📁 Saved locally as: `{filename}`")

            except Exception as e:
                st.error("❌ Something went wrong while generating the plan.")
                st.code(str(e))
