# import streamlit as st
# from endee import Endee
# from sentence_transformers import SentenceTransformer

# # 1. Page Setup
# st.set_page_config(page_title="Smart FAQ Bot", page_icon="🤖", layout="wide")

# @st.cache_resource
# def load_resources():
#     return Endee(), SentenceTransformer('all-MiniLM-L6-v2')

# client, model = load_resources()

# # 2. Initialize History as a list of dictionaries
# if "history" not in st.session_state:
#     st.session_state.history = []

# # 3. Sidebar for History (Stores both Q and A)
# with st.sidebar:
#     st.title("📜 Session History")
#     st.markdown("---")
#     if st.session_state.history:
#         # Show history in reverse (newest on top)
#         for entry in reversed(st.session_state.history):
#             with st.container():
#                 st.write(f"❓ **Q:** {entry['question']}")
#                 st.write(f"💡 **A:** {entry['answer']}")
#                 st.markdown("---")
#     else:
#         st.write("No questions answered yet!")
    
#     if st.button("Clear History"):
#         st.session_state.history = []
#         st.rerun()

# # 4. Main UI
# st.title("🤖 Smart FAQ Bot")
# query = st.text_input("Ask your doubt:", placeholder="How can I help you today?")

# if query:
#     try:
#         index = client.get_index("faq_index")
#         query_vec = model.encode(query).tolist()
        
#         # Search Endee
#         results = index.query(vector=query_vec, top_k=1) # Get top 1 for clean history
        
#         # Filter results based on similarity
#         valid_match = results[0] if results and results[0]['similarity'] > 0.6 else None

#         if valid_match:
#             answer = valid_match['meta']['answer']
#             actual_q = valid_match['meta']['question']
            
#             # Display results
#             st.subheader("Results:")
#             st.success(f"**Found a match:** {actual_q}")
#             st.info(answer)

#             # 5. Add to history ONLY if it's not already the last entry (prevents duplicates)
#             history_entry = {"question": query, "answer": answer}
#             if not st.session_state.history or st.session_state.history[-1] != history_entry:
#                 st.session_state.history.append(history_entry)
#         else:
#             # Custom error message as requested
#             st.error("Sorry, answer not found for the query.")
            
#     except Exception as e:
#         st.error(f"Error: {e}")
#         st.warning("Make sure you ran 'python ingest.py' first!")

import streamlit as st
import json
import os
from datetime import datetime
from endee import Endee
from sentence_transformers import SentenceTransformer

# 1. Page Setup
st.set_page_config(page_title="Smart FAQ Bot", page_icon="🤖", layout="wide")

HISTORY_FILE = "chat_history.json"

@st.cache_resource
def load_resources():
    return Endee(), SentenceTransformer('all-MiniLM-L6-v2')

client, model = load_resources()

# 2. Persistence Logic
def load_persistent_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save_persistent_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

# Initialize Session State
if "history" not in st.session_state:
    st.session_state.history = load_persistent_history()

# 3. Sidebar with Timestamps
with st.sidebar:
    st.title("📜 Saved History")
    st.markdown("---")
    if st.session_state.history:
        # Show newest on top
        for entry in reversed(st.session_state.history):
            # Display timestamp in a subtle way
            time_label = entry.get('timestamp', 'Earlier')
            with st.expander(f"🕒 {time_label}"):
                st.write(f"❓ **Q:** {entry['question']}")
                st.write(f"💡 **A:** {entry['answer']}")
    else:
        st.write("No saved history yet!")
    
    st.markdown("---")
    if st.button("Clear All History"):
        st.session_state.history = []
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
        st.rerun()

# 4. Main UI
st.title("🤖 Smart FAQ Bot")
query = st.text_input("Ask your doubt:", placeholder="Enter your question here...")

if query:
    try:
        index = client.get_index("faq_index")
        query_vec = model.encode(query).tolist()
        results = index.query(vector=query_vec, top_k=1)
        
        valid_match = results[0] if results and results[0]['similarity'] > 0.6 else None

        if valid_match:
            answer = valid_match['meta']['answer']
            actual_q = valid_match['meta']['question']
            
            # Show the "Found Match" success message you liked!
            st.success(f"**Found Match:** {actual_q}")
            
            st.subheader("💡 Answer:")
            st.info(answer)

            # Generate Timestamp
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Prepare and Save History
            new_entry = {
                "question": query, 
                "answer": answer,
                "timestamp": now
            }
            
            # Prevent double-saving if user clicks enter twice
            if not st.session_state.history or st.session_state.history[-1]['question'] != query:
                st.session_state.history.append(new_entry)
                save_persistent_history(st.session_state.history)
        else:
            st.error("Sorry, answer not found for the query.")
            
    except Exception as e:
        st.error(f"Error accessing database: {e}")