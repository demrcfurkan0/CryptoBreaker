import time

class PaddingOracleAnalyzer:
    def __init__(self, oracle_func):
        """
        oracle_func: Hedef sistemin padding hatası verip vermediğini 
        dönen bir fonksiyon (True/False).
        """
        self.oracle = oracle_func

    def test_vulnerability(self, ciphertext):
        print(f"[*] Padding Oracle zafiyeti test ediliyor...")
        # Bir blok manipülasyonu yaparak sunucunun tepkisini ölçüyoruz
        # Senior Notu: Gerçekte burada son bloğu değiştirip 500 hatası mı 
        # yoksa özel bir "Padding Error" mı geliyor ona bakarız.
        
        start_time = time.time()
        is_vulnerable = self.oracle(ciphertext)
        end_time = time.time()
        
        # Zaman tabanlı (timing attack) analizi için süreyi de tutuyoruz
        return is_vulnerable