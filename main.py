from core.identifier import CryptoIdentifier
from core.exploiter import XorBruteForcer

def main():
    print("""
    #######################################
    #        CryptoBreaker v0.1           #
    #   Senior-Junior Collaboration Lab   #
    #######################################
    """)
    
    # Test verimiz (Hex formatında)
    raw_input = "1b111a02111b061d151b1f0611020211021c1d021703061d"
    
    # 1. ADIM: Tanımlama
    print(f"[>] Girdi: {raw_input}")
    identifier = CryptoIdentifier(raw_input)
    analysis_report = identifier.identify()
    print(f"[!] Analiz Raporu: {analysis_report}")

    # 2. ADIM: Karar Mekanizması
    if identifier.is_hex() or identifier.is_base64():
        print("\n[*] Olası encode/encrypt tespiti. XOR Brute-Force başlatılıyor...")
        
        # 3. ADIM: Sömürme (Exploit)
        cracker = XorBruteForcer(raw_input)
        top_results = cracker.single_byte_xor()
        
        print("\n[+] En Yüksek Puanlı Sonuçlar:")
        print("-" * 40)
        for idx, res in enumerate(top_results, 1):
            print(f"{idx}. Key: {hex(res['key'])} | Score: {res['score']:.2f} | Metin: {res['text']}")
        print("-" * 40)
    else:
        print("[?] Veri bilinen bir kriptografik formatta değil.")

if __name__ == "__main__":
    main()