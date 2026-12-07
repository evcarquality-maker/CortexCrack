# 🧠 CortexCrack: Autonomous Memory Recovery Engine

CortexCrack is a next-generation cryptographic recovery tool. Instead of blindly brute-forcing 256-bit encrypted wallets (which takes billions of years), it uses **Temporal Forensics**, **Human Memory Decay Theory**, and a **Local AI Helper** to compress the search space into milliseconds.

## 🧠 The Theory
1. **256-Bit Anchor:** The file's Path, Creation Time, and Encrypted Payload are hashed into an unbreakable 256-bit lock.
2. **Temporal Forensics:** The tool queries the Blockchain to find the exact "Era" the wallet was created.
3. **Memory Decay Compression:** The AI Helper analyzes the era and the user's memory confidence to predict how the password was formed.
4. **Autonomous Hashcat Execution:** It generates a highly targeted wordlist/mask and fires it at the GPU.

## 🚀 Recovery Tiers

CortexCrack adapts to how much you remember about your password.

*   **Tier 1: Manual (High Confidence):** You know exactly what the password is (e.g., `Bella2014!`). The tool tests exact permutations. (Finishes in milliseconds).
*   **Tier 2: Mid-Level (Partial Memory):** You remember the word and year, but forgot the symbols/capitalization. The tool applies standard mutation rules (`best64.rule`).
*   **Tier 3: Autonomous (Address Only):** You have zero memory of the password. The AI Helper analyzes the blockchain era and automatically builds a brute-force Mask Attack based on how humans created passwords in that specific year.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/CortexCrack.git
   cd CortexCrack

pip install -r requirements.txt

💻 Usage
Option A: CLI (Autonomous Mode)
Run the engine directly from your command line (Windows CMD, Linux, or Colab).

bash
# Tier 3 (Autonomous) Example
python cortex_cli.py --address "1A1zP1e..." --key "6PRVW..." --word "bella" --tier 3

Option B: Web UI Mode (Streamlit)
Run the graphical interface:

bash
streamlit run cortex_web.py
☕ Support the Project
If this tool helped you recover your assets or if you love the "Memory Decay" theory, consider supporting the development!

Support Address: 1000335488807

⚠️ Disclaimer
This tool is strictly for educational purposes and recovering your own lost wallets. Do not use it on wallets you do not own. The author is not responsible for any misuse or illegal activity.
