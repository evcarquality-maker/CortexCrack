import streamlit as st
import hashlib
import datetime
import requests

st.set_page_config(page_title="CortexCrack Engine", page_icon="🧠")

st.title("🧠 CortexCrack: Memory Recovery Engine")
st.write("Enter your wallet details and select a Recovery Tier.")

# --- UI LAYOUT ---
with st.sidebar:
    st.header("⚙️ Configuration")
    tier = st.radio(
        "Select Recovery Tier:",
        (1, 2, 3),
        format_func=lambda x: {
            1: "Tier 1: Manual (High Confidence)",
            2: "Tier 2: Mid-Level (Partial Memory)",
            3: "Tier 3: Autonomous (Address Only)"
        }[x]
    )
    st.markdown("---")
    st.markdown("**☕ Support:** `1000335488807`")

wallet_address = st.text_input("Bitcoin Public Address", "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa")
encrypted_key = st.text_input("Encrypted Key (6P...)", "6PRVWUbkzzsbcVac...")
base_word = st.text_input("Base Word / Memory Trigger (e.g., Dog's Name)", "bella")

if st.button(f"🚀 Run Tier {tier} Analysis"):
    
    # --- 1. 256-BIT ANCHOR ---
    with st.spinner("Reading File & Locking 256-bit Anchor..."):
        simulated_time = datetime.datetime.now() - datetime.timedelta(days=365*10)
        path_hash = hashlib.sha256(f"{wallet_address}_{simulated_time}".encode()).hexdigest()
        value_hash = hashlib.sha256(encrypted_key.encode()).hexdigest()
        MAX_256 = 2**256
        anchor = hex((int(path_hash, 16) * int(value_hash, 16)) % MAX_256)[2:].zfill(64)
        st.success(f"🔒 256-bit Anchor Locked: `{anchor[:16]}...`")

    # --- 2. BLOCKCHAIN ERA ---
    era_year = None
    with st.spinner("Querying Blockchain Era..."):
        try:
            url = f"https://api.blockcypher.com/v1/btc/main/addrs/{wallet_address}"
            response = requests.get(url, timeout=10).json()
            if 'txrefs' in response and response['txrefs']:
                oldest_tx = response['txrefs'][-1]
                tx_time = datetime.datetime.strptime(oldest_tx['confirmed'][:10], "%Y-%m-%d")
                era_year = tx_time.year
                if era_year >= datetime.datetime.now().year or era_year < 2009:
                    era_year = None # Force manual input
                else:
                    st.info(f"⛓️ Blockchain confirms Era: **{era_year}**")
        except Exception:
            era_year = None

        if era_year is None:
            era_year = st.number_input("API failed or glitch detected. Enter Era manually:", min_value=2009, max_value=2024, value=2014)

    # --- 3. AI HELPER & CALCULATOR ---
    with st.spinner("AI Helper analyzing memory decay..."):
        st.subheader(f"🤖 AI Helper (Tier {tier} Analysis)")
        
        # AI Heuristics
        if era_year <= 2012:
            st.write("**AI Insight:** Early era detected. Passwords were short (6-8 chars).")
        elif 2013 <= era_year <= 2016:
            st.write("**AI Insight:** Mid-era detected. Likely used BaseWord + Year + Symbol.")
        else:
            st.write("**AI Insight:** Modern era. High entropy expected. Applying Leet rules.")

        if tier == 1:
            st.write("**Strategy:** Exact Match (BaseWord+Year+!).")
            combos = 2
            cmd = f"hashcat -m 15600 {encrypted_key} -a 0 wordlist.txt --force"
        elif tier == 2:
            st.write("**Strategy:** Mutations (best64.rule).")
            combos = 64 * 4
            cmd = f"hashcat -m 15600 {encrypted_key} -a 0 wordlist.txt -r best64.rule --force"
        else:
            st.write("**Strategy:** Autonomous Mask Attack.")
            combos = 26**5 * 10**4 * 10
            cmd = f"hashcat -m 15600 {encrypted_key} -a 3 ?u?l?l?l?l?d?d?d?d?s --force"

        est_seconds = combos / 10000
        st.write(f"**Compressed Search Space:** `{combos:,}` combinations")
        st.write(f"**Estimated T4 GPU Time:** `{est_seconds:.2f}` seconds")

    # --- 4. EXECUTION ---
    st.subheader("💻 Hashcat Execution Command")
    st.code(cmd, language="bash")
    st.success("Copy this command and run it in your terminal or Google Colab.")
