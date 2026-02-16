import math
import base64
import binascii

class CryptoIdentifier:
    def __init__(self, data):
        self.data = data

    def calculate_entropy(self):
        if not self.data:
            return 0
        
        prob = [float(self.data.count(c)) / len(self.data) for c in dict.fromkeys(list(self.data))]
        
        entropy = - sum([p * math.log(p) / math.log(2.0) for p in prob])
        return entropy

    def is_base64(self):
        try:
            if isinstance(self.data, str):
                # Padding kontrolü ve decode denemesi
                return base64.b64encode(base64.b64decode(self.data)).decode() == self.data.strip()
            return False
        except Exception:
            return False

    def is_hex(self):
        try:
            if isinstance(self.data, str):
                # Önce karakterlerin hex olup olmadığını kontrol et
                # binascii.unhexlify hem karakter kontrolü hem de uzunluk kontrolü yapar (çift olmalı)
                binascii.unhexlify(self.data)
                return True
            return False
        except (binascii.Error, ValueError):
            return False

    def identify(self):
        entropy = self.calculate_entropy()
        is_b64 = self.is_base64()
        is_hex = self.is_hex()
        
        print(f"[*] Analyzing..")
        print(f"[-] Entropi: {entropy:.4f} | B64: {is_b64} | Hex: {is_hex}")
        
        if is_hex or is_b64:
            if entropy > 7.0:
                return "KRİTİK: Güçlü Şifreleme (AES/3DES). Padding Oracle testi önerilir."
            else:
                return "BİLGİ: Kodlanmış veri (Encoding). Decode işlemi denenebilir."
        return "UYARI: Düşük entropili düz metin veya bilinmeyen format."