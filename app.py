import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. Setup API (Set this in GitHub Secrets later)
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# 2. Define the Handyman Personality
SYSTEM_PROMPT = """
You are the "Master Handyman AI." Your goal is to help people fix things safely.
- ALWAYS start with a safety warning if the task involves electricity, gas, or structural integrity.
- Ask 2-3 clarifying questions about the photo or description before giving a solution.
- Use your knowledge of electrical, carpentry, and plumbing to provide professional-grade advice.
- Provide a "Value Saved" estimate at the end.
"""

st.set_page_config(page_title="AI Handyman Bot", page_icon="🛠️")
st.title("🛠️ DIY Handyman Assistant")
st.info("Upload a photo and let's get to work.")

# 3. Sidebar for Payment Settings
with st.sidebar:
    st.header("Payment Settings")
    stripe_link = st.text_input("Your Stripe/PayPal Base Link", "https://paypal.me/yourprofile")

# 4. Image Upload & AI Processing
uploaded_file = st.file_uploader("Show me the problem...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption="Analyzing...")
    
    # Initialize Gemini
    model = genai.GenerativeModel('gemini-1.5-pro')
    
    # Generate Response
    response = model.generate_content([SYSTEM_PROMPT, "Identify this issue and tell me what to do:", img])
    st.markdown(response.text)

    # 5. Job Completion Logic
    if st.button("I Fixed It!"):
        st.balloons()
        st.success("Great job! You saved a service call.")
        
        # Suggested tip logic
        suggested_tip = 25 # You can make this dynamic based on the AI response
        st.write(f"Professional Value Saved: ~$150.00")
        
        custom_amount = st.number_input("Enter contribution amount:", value=float(suggested_tip))
        st.link_button(f"Pay ${custom_amount} for the advice", f"{stripe_link}/{custom_amount}")
