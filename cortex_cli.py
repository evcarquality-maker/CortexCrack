import argparse
import hashlib
import datetime
import requests
import subprocess
import shutil
import sys

GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
CYAN = '\033[96m'
RESET = '\033[0m'

class AIHelper:
    """Predicts human password behavior based on the blockchain era."""
    def __init__(self, era_year, base_word):
        self.era = era_year
        self.base_word = base_word.lower()

    def analyze(self):
        print(f"\n{CYAN}[🤖 AI Helper] Analyzing Era ({self.era}) and Memory Trace...{RESET}")
        
        if self.era <= 2012:
            print(f"{YELLOW}[🤖 AI Helper] Early Bitcoin Era detected. Passwords were often simple (6-8 chars). Testing short masks.{RESET}")
            return "?u?l?l?l?l?d?d"
        elif 2013 <= self.era <= 2016:
            print(f"{YELLOW}[🤖 AI Helper] 2013-2016 Era detected. Users often used BaseWord + Year + Symbol.{RESET}")
            return "word_year_symbol"
        else:
            print(f"{YELLOW}[🤖 AI Helper] Modern Era detected. High entropy expected. Testing Leet Speak and complex rules.{RESET}")
            return "best64.rule"

class CortexCrackCLI:
    def __init__(self, address, encrypted_key, base_word, confidence, tier):
        self.address = address
        self.encrypted_key = encrypted_key
        self.base_word = base_word
        self.confidence = confidence
        self.tier = tier
        self.era_year = 2014 # Default fallback

    def banner(self):
        print(f"{CYAN}===================================================={RESET}")
        print(f"{CYAN}   🧠 CORTEXCRACK: TIER {self.tier} ENGINE 🧠{RESET}")
        print(f"{CYAN}===================================================={RESET}")

    def run_anchor(self):
        print(f"\n{YELLOW}[*] PHASE 1: Locking 256-bit Anchor...{RESET}")
        simulated_time = datetime.datetime.now() - datetime.timedelta(days=365*10)
        path_hash = hashlib.sha256(f"{self.address}_{simulated_time}".encode()).hexdigest()
        value_hash = hashlib.sha256(self.encrypted_key.encode()).hexdigest()
        MAX_256 = 2**256
        anchor = hex((int(path_hash, 16) * int(value_hash, 16)) % MAX_256)[2:].zfill(64)
        print(f"{GREEN}[+] Anchor Locked: {anchor[:32]}...{RESET}")

    def run_blockchain_thinking(self):
        print(f"\n{YELLOW}[*] PHASE 2: Temporal Forensics (Blockchain Era)...{RESET}")
        print(f"[*] Querying: {self.address}")
        try:
            url = f"https://api.blockcypher.com/v1/btc/main/addrs/{self.address}"
            response = requests.get(url, timeout=10).json()
            
            if 'n_tx' in response and response['n_tx'] > 0 and 'txrefs' in response and response['txrefs']:
                oldest_tx = response['txrefs'][-1]
                tx_time = datetime.datetime.strptime(oldest_tx['confirmed'][:10], "%Y-%m-%d")
                era = tx_time.year
                current_year = datetime.datetime.now().year
                
                if era >= current_year or era < 2009:
                    print(f"{RED}[!] API glitch detected (too many transactions). Using fallback era.{RESET}")
                    self.era_year = int(input(f"{YELLOW}[?] Enter the year the wallet was created (e.g., 2014): {RESET}"))
                else:
                    self.era_year = era
                    print(f"{GREEN}[+] Blockchain confirms Era: {self.era_year}{RESET}")
            else:
                print(f"{RED}[!] No transactions found. Assuming default era.{RESET}")
                self.era_year = int(input(f"{YELLOW}[?] Enter the year the wallet was created (e.g., 2014): {RESET}"))
        except Exception as e:
            print(f"{RED}[!] API Error: {e}. Using default.{RESET}")
            self.era_year = int(input(f"{YELLOW}[?] Enter the year the wallet was created (e.g., 2014): {RESET}"))

    def run_compressor(self):
        print(f"\n{YELLOW}[*] PHASE 3: Memory Decay Calculator (Tier {self.tier})...{RESET}")
        
        ai = AIHelper(self.era_year, self.base_word)
        ai_strategy = ai.analyze()

        if self.tier == 1:
            # TIER 1: Manual Exact Match
            print(f"{GREEN}[+] Tier 1: Manual Exact Match. Testing specific permutations.{RESET}")
            wordlist = [f"{self.base_word.capitalize()}{self.era_year}!", f"{self.base_word.lower()}{self.era_year}!"]
            with open("cortex_wordlist.txt", "w") as f:
                f.write("\n".join(wordlist))
            print(f"{GREEN}[+] Generated {len(wordlist)} exact words.{RESET}")
            return "hashcat -m 15600 " + self.encrypted_key + " -a 0 cortex_wordlist.txt --force"

        elif self.tier == 2:
            # TIER 2: Mid-Level (Wordlist + Rules)
            print(f"{YELLOW}[*] Tier 2: Mid-Level. Applying mutations (best64.rule).{RESET}")
            wordlist = [self.base_word, f"{self.base_word}{self.era_year}"]
            with open("cortex_wordlist.txt", "w") as f:
                f.write("\n".join(wordlist))
            print(f"{GREEN}[+] Generated base wordlist. Applying rules.{RESET}")
            return "hashcat -m 15600 " + self.encrypted_key + " -a 0 cortex_wordlist.txt -r best64.rule --force"

        else:
            # TIER 3: Autonomous / Address-Only Mode (Mask Attack)
            print(f"{RED}[*] Tier 3: Autonomous Mode. Zero Memory Assumed.{RESET}")
            print(f"{YELLOW}[🤖 AI Helper] Recommending Mask Attack based on Era.{RESET}")
            
            if ai_strategy == "word_year_symbol":
                mask = "?u?l?l?l?l?d?d?d?d?s"
            else:
                mask = "?u?l?l?l?l?l?d?d?s"
                
            print(f"{GREEN}[+] AI Generated Mask: {mask}{RESET}")
            return f"hashcat -m 15600 {self.encrypted_key} -a 3 {mask} --force"

    def run_execution(self, command_str):
        print(f"\n{YELLOW}[*] PHASE 4: Autonomous Execution Engine...{RESET}")
        
        hashcat_path = shutil.which("hashcat")
        if not hashcat_path:
            print(f"{RED}[!] Hashcat not found in system PATH.{RESET}")
            print(f"{CYAN}Command to run manually:\n{command_str}{RESET}")
            return

        print(f"{CYAN}[*] Executing: {command_str}{RESET}")
        
        try:
            process = subprocess.Popen(command_str.split(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in process.stdout:
                if "Status" in line or "Cracked" in line or "Recovered" in line:
                    print(f"{CYAN}{line.strip()}{RESET}")
            process.wait()
            
            if process.returncode == 0:
                print(f"\n{GREEN}===================================={RESET}")
                print(f"{GREEN}🎉 CRACKED! Password found!{RESET}")
                print(f"{GREEN}===================================={RESET}")
            else:
                print(f"\n{YELLOW}[*] Hashcat finished. Password not found in this search space.{RESET}")
                
        except KeyboardInterrupt:
            print(f"\n{RED}[!] Attack manually stopped by user.{RESET}")
        except Exception as e:
            print(f"\n{RED}[!] Execution Error: {e}{RESET}")

    def run(self):
        self.banner()
        self.run_anchor()
        self.run_blockchain_thinking()
        cmd = self.run_compressor()
        self.run_execution(cmd)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CortexCrack Autonomous CLI")
    parser.add_argument("--address", required=True, help="Bitcoin Public Address")
    parser.add_argument("--key", required=True, help="Encrypted Private Key (6P...)")
    parser.add_argument("--word", default="unknown", help="Memory Trigger (e.g., 'bella')")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3], default=3, help="1=Manual, 2=Mid, 3=Autonomous")
    
    args = parser.parse_args()
    
    tool = CortexCrackCLI(args.address, args.key, args.word, 50, args.tier)
    tool.run()
