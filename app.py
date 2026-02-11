import streamlit as st
from agent import research_agent

st.set_page_config(page_title="AI Research Agent", page_icon="🤖")

st.title("🤖 AI Research Agent")
st.write("Enter a topic and generate a structured research report.")

topic = st.text_input("Enter Research Topic")

if st.button("Generate Report"):
    if topic:
        with st.spinner("Researching... Please wait ⏳"):
            report, sources = research_agent(topic)

        st.success("Research Completed ✅")

        # Show Report
        st.markdown("## 📄 Final Report")
        st.write(report)

        # Download Button
        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name="research_report.txt",
            mime="text/plain"
        )

        # Show Sources
        if sources:
            st.markdown("## 🔗 Sources")
            for i, link in enumerate(sources, 1):
                st.markdown(f"{i}. [{link}]({link})")

    else:
        st.warning("Please enter a topic.")
