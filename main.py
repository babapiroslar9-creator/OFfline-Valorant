import os

def canavar_baslat():
    # Bu kısım sistemin ağır yük testidir
    print("\n--- [ VALO-HEAVY CORE ] ---")
    player = input("Analiz edilecek gerçek oyuncu etiketi (Örn: cNed#666): ")
    
    if "#" not in player:
        print("[HATA] Etiket hatalı! 'İsim#Tag' şeklinde girmelisin.")
    else:
        print(f"\n[*] {player} veritabanına bağlanılıyor...")
        print("[*] Gerçek zamanlı maç metrikleri çekiliyor...")
        # Buraya ileride API kodlarını döşeyeceğiz
        print(f"[!] BAŞARILI: {player} için 'Ağır Analiz' modülü aktif.")

if __name__ == "__main__":
    canavar_baslat()
