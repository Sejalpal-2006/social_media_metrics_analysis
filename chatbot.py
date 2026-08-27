import streamlit as st
from google import genai

def render_floating_chatbot(df):
    # Gemini client shuru karna (Free key ke sath)
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    
    # Data summary 
    data_summary = "OUR PERFORMANCE DATA:\n"
    for platform in df['platform'].unique():
        p_rows = df[df['platform'] == platform]
        p_imp = p_rows['impressions'].sum()
        p_clk = p_rows['clicks'].sum()
        p_ctr = (p_clk / p_imp) * 100 if p_imp > 0 else 0
        data_summary += f"- {platform}: {p_imp:,} Impressions, {p_clk:,} Clicks, CTR: {p_ctr:.2f}%\n"

    system_instructions = f"You are an expert CMO marketing assistant. Answer based ONLY on this data:\n{data_summary}"

    # Chat history set karna
    if "messages" not in st.session_state:
        st.session_state.messages = []

    st.markdown("### 💬 Free AI Assistant")
    
    with st.popover("🤖 Open Chat Bot", use_container_width=True):
        # Purane messages dikhana
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
        
        # User input box
        if user_query := st.chat_input("Ask anything about the dashboard..."):
            with st.chat_message("user"):
                st.markdown(user_query)
            st.session_state.messages.append({"role": "user", "content": user_query})
            
            with st.chat_message("assistant"):
                with st.spinner("Gemini is thinking..."):
                    # Gemini ka free model use karna (gemini-2.5-flash)
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=user_query,
                        config={'system_instruction': system_instructions}
                    )
                    gemini_answer = response.text
                    st.markdown(gemini_answer)
                    
            st.session_state.messages.append({"role": "assistant", "content": gemini_answer})
            st.rerun()