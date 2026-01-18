import streamlit as st
import requests
import json
from concurrent.futures import ThreadPoolExecutor

# CONFIGURATION
CHAIRMAN_URL = "http://localhost:11434"
CHAIRMAN_MODEL = "mistral" 

COUNCIL_MEMBERS = [
    # 1. MEMBER A (GPT4All - Friend 1)
    {
        "name": "Member A (GPT4All @ 10.1.170.123)", 
        "url": "http://10.1.170.123:5000/invoke", 
        "type": "custom"
    },
    
    # 2. MEMBER B (Hugging Face - Rachid)
 
    {
        "name": "Member B (Hugging Face @ 10.1.171.202)", 
        "url": "http://10.1.171.202:5000/invoke", 
        "type": "custom"
    },
     # 3. MEMBER D TinyLlama-1.1B)
   
    {
        "name": "Member D (Model 3 @ 10.1.179.154)", 
        "url": "http://10.1.179.154:8000/invoke", 
        "type": "custom"
    },
    # 4. MEMBER c deva mistral)
    
    {
        "name": "Member C (Model 3 @ 10.1.162.180)", 
        "url": "http://10.1.162.180:8000/invoke", 
        "type": "custom"
    }

]


# --- NETWORK HELPER ---
def query_node(member, prompt):
    url = member['url']
    try:
        # Both friends now use our standard 'custom' Python format
        if member['type'] == 'custom':
            payload = {"model": "default", "prompt": prompt}
            # Rachid might be slower, so we give 120s timeout
            response = requests.post(url, json=payload, timeout=120)
            
            if response.status_code == 200:
                return response.json().get('response', "Error: Empty response")
            else:
                return f"Error {response.status_code}: {response.text}"

    except requests.exceptions.ConnectionError:
        return f"❌ Disconnected: Cannot reach {member['name']}"
    except Exception as e:
        return f"❌ Error: {e}"

# --- UI CODE ---
st.set_page_config(layout="wide", page_title="Distributed LLM Council")
st.title("🏛️ The Grand LLM Council")
st.warning("⚠️ Network Check: Ensure you can reach both IPs (172.x and 10.1.x)!")

query = st.text_area("Question:", "What is the capital of France?")

if st.button("🚀 Convene Council"):
    
    # STAGE 1
    st.divider()
    st.header("Stage 1: Gathering Opinions")
    
    results = {}
    tabs = st.tabs([m['name'] for m in COUNCIL_MEMBERS])
    
    with ThreadPoolExecutor() as executor:
        future_map = {executor.submit(query_node, m, query): m for m in COUNCIL_MEMBERS}
        
        for i, future in enumerate(future_map):
            member = future_map[future]
            res = future.result()
            results[member['name']] = res
            with tabs[i]:
                if "❌" in res:
                    st.error(res)
                else:
                    st.success("Connected!")
                    st.write(res)

    # STAGE 3
    st.divider()
    st.header("Stage 3: Chairman's Verdict")
    
    # Filter valid answers
    valid_answers = {k:v for k,v in results.items() if "❌" not in v and "Error" not in v}
    
    if valid_answers:
        final_prompt = f"""
        You are the Chairman.
        Query: {query}
        Council Responses: {json.dumps(valid_answers)}
        
        1. Compare the answers.
        2. Pick the BEST answer (Winner).
        3. Synthesize a final conclusion.
        
        Format:
        🏆 **Best Member:** [Name]
        📝 **Reason:** [Why]
        -----------------------
        **Final Answer:** [Synthesis]
        """
        
        with st.spinner("Analyzing..."):
            try:
                resp = requests.post(f"{CHAIRMAN_URL}/api/generate", 
                                     json={"model": CHAIRMAN_MODEL, "prompt": final_prompt, "stream": False})
                st.markdown(resp.json()['response'])
            except Exception as e:
                st.error(f"Chairman Error: {e}")
    else:
        st.error("No valid responses received.")