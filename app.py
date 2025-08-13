import streamlit as st
from memory import MemoryManager
from llm_chain import get_llm_chain

st.set_page_config(page_title="Simple AI Assistant", layout="centered")
st.title("🧠 Simple AI Assistant")

memory = MemoryManager()
llm_chain = get_llm_chain()

if "history" not in st.session_state:
    st.session_state["history"] = []

user_input = st.text_input("Ask a question:", "", key="user_input")

if st.button("Send") and user_input:
    # Save user message to memory
    memory.save_message(user_input, metadata={"role": "user"})
    # Get similar context from memory
    similar = memory.get_similar(user_input)
    context = "\n".join([doc.page_content for doc in similar]) if similar else ""
    # Run LLM chain
    response = llm_chain.run({"question": user_input + "\nContext: " + context})
    # Save assistant response to memory
    memory.save_message(response, metadata={"role": "assistant"})
    # Update history
    st.session_state["history"].append((user_input, response))

# Display conversation history
for user_msg, ai_msg in st.session_state["history"]:
    st.markdown(f"**You:** {user_msg}")
    st.markdown(f"**Assistant:** {ai_msg}")
