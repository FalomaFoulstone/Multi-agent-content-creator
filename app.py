import streamlit as st
from agents import run_agent_team

st.set_page_config(page_title="Multi-Agent Content Creator", page_icon="🤖")
st.title("🤖 Multi-Agent Content Creator")
st.write("Enter a topic, and watch the Researcher and Writer agents work together!")

topic = st.text_input("What should the agents write about?", placeholder="e.g., The future of solid-state batteries")

if st.button("Generate Content"):
    if not topic:
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Agents are researching and writing... check your VS Code terminal to see their thought process!"):
            try:
                final_result = run_agent_team(topic)
                
                st.success("Task Complete!")
                st.markdown("### Final Output")
                st.markdown(final_result)
            except Exception as e:
                st.error(f"An error occurred: {e}")