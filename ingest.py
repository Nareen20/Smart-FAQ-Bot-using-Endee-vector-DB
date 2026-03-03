import json
import time
from endee import Endee
from sentence_transformers import SentenceTransformer

# 1. Setup
client = Endee() 
model = SentenceTransformer('all-MiniLM-L6-v2') 

def append_knowledge():
    index_name = "faq_index"
    
    # 2. Reference the existing index
    try:
        index = client.get_index(index_name)
    except Exception:
        st.error("Index not found. Please run the initial setup first.")
        return

    # 3. Load the new shopping faqs.json
    with open('faqs.json', 'r') as f:
        data = json.load(f)

    # 4. Vectorize and Prepare with UNIQUE IDs
    points = []
    for i, item in enumerate(data):
        print(f"Vectorizing Shopping FAQ {i+1}...")
        vector = model.encode(item['question']).tolist()
        points.append({
            "id": f"shop_{i}", # Unique prefix to avoid overwriting id_0, id_1
            "vector": vector,
            "meta": {"question": item['question'], "answer": item['answer']}
        })

    # 5. Upsert (This adds them to the existing index)
    index.upsert(points)
    print(f"\n✅ SUCCESS: {len(points)} Shopping FAQs appended to '{index_name}'!")

if __name__ == "__main__":
    append_knowledge()