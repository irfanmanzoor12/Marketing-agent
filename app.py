
import streamlit as st
import google.generativeai as genai
import os

# --- Page Configuration ---
st.set_page_config(
    page_title="Marketing Agent Dashboard",
    page_icon="🤖",
    layout="centered"
)

# --- Authentication ---
# Use st.secrets for deployment, but allow local override for development
try:
    # This is the recommended way for Streamlit deployment
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except (KeyError, FileNotFoundError):
    # Allow developers to set the key locally for testing
    # You can set this as an environment variable or paste it here directly for a quick test
    # For example: GEMINI_API_KEY = "YOUR_API_KEY_HERE"
    # IMPORTANT: Do not commit your key directly into the code if you are using Git.
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")


# --- Agent Configuration ---
# This function configures the agent with the API key
def get_agent():
    if not GEMINI_API_KEY:
        st.error("GEMINI_API_KEY is not set. Please add it to your environment or Streamlit secrets.")
        st.stop()
    
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    return model

# --- UI and Agent Logic ---
st.title("🤖 Marketing Agent Dashboard")
st.write("This tool helps you generate marketing content for the Karachi Film School.")

# --- Agent Persona and Task Selection ---
agent_persona = st.selectbox(
    "Choose an Agent Persona:",
    ["Social Media Manager", "Blog Post Writer", "Webinar Planner"]
)

st.write("---")

if agent_persona == "Social Media Manager":
    st.header("Social Media Content Generation")
    prompt_instruction = "You are a creative Social Media Manager for the Karachi Film School. Your goal is to create an engaging social media post."
    task_prompt = st.text_area("Enter your command for the social media post:", height=100, placeholder="e.g., Create a Facebook post about our new Cinematography workshop.")

elif agent_persona == "Blog Post Writer":
    st.header("Blog Post Generation")
    prompt_instruction = "You are an expert Content Writer for the Karachi Film School. Your goal is to write an informative and SEO-friendly blog post."
    task_prompt = st.text_area("Enter the topic for the blog post:", height=100, placeholder="e.g., A beginner's guide to the Rule of Thirds in filmmaking.")

else: # Webinar Planner
    st.header("Webinar Content Generation")
    prompt_instruction = "You are a strategic Event Coordinator for the Karachi Film School. Your goal is to plan and create promotional content for a webinar."
    task_prompt = st.text_area("Enter the topic for the webinar:", height=100, placeholder="e.g., Plan a webinar titled 'From Idea to Script: An Introduction to Screenwriting'.")


if st.button("Run Agent"):
    if not task_prompt:
        st.warning("Please enter a command or topic for the agent.")
    else:
        agent = get_agent()
        
        # Combine the persona instruction with the user's task
        full_prompt = f"{prompt_instruction}\n\nTASK: {task_prompt}"
        
        with st.spinner("🤖 Agent is thinking..."):
            try:
                response = agent.generate_content(full_prompt)
                st.subheader("Agent Output:")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")

st.write("---")
st.info("To run this app, you need to set your GEMINI_API_KEY. For local testing, you can set it as an environment variable: `set GEMINI_API_KEY=YOUR_API_KEY` (Windows) or `export GEMINI_API_KEY=YOUR_API_KEY` (macOS/Linux)")
