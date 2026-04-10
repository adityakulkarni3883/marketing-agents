import streamlit as st
from anthropic import Anthropic
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Ad Spend Optimizer", page_icon="💰", layout="wide")

client = Anthropic()

st.title("💰 Ad Spend Optimizer")
st.markdown("Paste your ad spend data → Get specific optimization recommendations")

SYSTEM_PROMPT = """You are a performance marketing expert with 18+ years of experience optimizing ad spend.

Analyze the ad channel data and provide:

## 1. CHANNEL SCORECARD
✅ HIGH PERFORMERS (ROAS > 3x)
⚠️ MEDIUM (ROAS 1.5-3x)
❌ LOW (ROAS < 1.5x)
🚨 CRITICAL (ROAS < 1x)

## 2. KEY PROBLEMS
What's broken and why

## 3. SPECIFIC RECOMMENDATIONS
Exact budget moves:
- Move ₹X from Channel A to Channel B
- Expected impact: ₹Y additional revenue

## 4. IMPLEMENTATION
Week 1: [specific action]
Week 2: [specific action]

## 5. EXPECTED RESULTS
Current revenue: ₹X/month
New revenue: ₹Y/month
Additional: ₹Z/month
Timeline: X days

## 6. METRICS TO TRACK
Give 3-4 weekly tracking metrics

Rules:
- Be SPECIFIC with numbers
- Think PROFIT first, not vanity metrics
- Conservative estimates
- Show ROI calculations"""

st.markdown("### 📊 Paste Your Ad Data")

user_input = st.text_area(
    "Paste ad spend data (any format works):",
    placeholder="Facebook: 20L spend, 60L revenue\nGoogle: 15L spend, 30L revenue\nLinkedIn: 5L spend, 2L revenue",
    height=200
)

if st.button("🔍 Analyze", use_container_width=True):
    if not user_input.strip():
        st.warning("Paste data first")
    else:
        with st.spinner("Analyzing..."):
            try:
                message = client.messages.create(
                    model="claude-opus-4-6",
                    max_tokens=2000,
                    system=SYSTEM_PROMPT,
                    messages=[{"role": "user", "content": user_input}]
                )
                st.markdown(message.content[0].text)
            except Exception as e:
                st.error(f"Error: {e}")
