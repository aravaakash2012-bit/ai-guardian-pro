import streamlit as st
import re

# --- THE SCANNER BRAIN ---
def sanitize_prompt(text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    api_key_pattern = r'(?:sk|ai|key|token)-[a-zA-Z0-9]+'
    secret_pattern = r'(?:password|passwd|secret|token|private_key)\s*[:=]\s*\S+'
    
    safe_text = re.sub(email_pattern, "[REDACTED EMAIL]", text)
    safe_text = re.sub(phone_pattern, "[REDACTED PHONE]", safe_text)
    safe_text = re.sub(api_key_pattern, "[REDACTED API KEY]", safe_text)
    safe_text = re.sub(secret_pattern, "password = [REDACTED SECRET]", safe_text, flags=re.IGNORECASE)
    
    return safe_text

# --- WEB PAGE LAYOUT ---
st.set_page_config(page_title="AI Guardian Pro", page_icon="🛡️", layout="centered")

st.title("🛡️ AI Guardian Pro")
st.subheader("Local-First Security for Generative AI Prompts")
st.write("Sanitize your prompts instantly before sending them to cloud LLMs like Google Gemini or ChatGPT.")

st.markdown("---")

# User Input area
user_input = st.text_area("Drop your raw prompt or code snippet below:", height=150, placeholder="e.g., My email is test@test.com and api_key='sk-1234'...")

if st.button("RUN SECURITY SHIELD", type="primary"):
    if user_input.strip() == "":
        st.warning("Please enter some text first!")
    else:
        # Run sanitation
        clean_text = sanitize_prompt(user_input)
        
        # Display Success State
        st.success("🔒 Prompt Sanitized Successfully!")
        
        # Output result inside a clean code box so users can copy it with 1 click
        st.markdown("### **Safe Prompt Output:**")
        st.code(clean_text, language="text")
        
        st.info("💡 Click the copy icon in the top right of the gray box above to safely paste it into your AI browser tab!")