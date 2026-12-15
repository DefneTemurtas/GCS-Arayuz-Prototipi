"""
M.E.T.E. Yazılım Ekibi - Proje 3: GCS (Yer Kontrol İstasyonu) Arayüz Prototipi
Kütüphane: CustomTkinter

Bu program koyu temalı bir operatör ekranı oluşturur:
  - Sahte (mock) Derinlik, Batarya ve Sıcaklık verileri (etiket + ilerleme çubuğu)
  - Terminale acil durum mesajı yazdıran "Sistemi Durdur (Kill Switch)" butonu

Çalıştırma:  python3 gcs_arayuz.py
"""

import customtkinter as ctk

# ---------------------------------------------------------------
# 1. TEMA AYARLARI
# ---------------------------------------------------------------
ctk.set_appearance_mode("dark")          # Koyu tema
ctk.set_default_color_theme("blue")      # Varsayılan vurgu rengi

# ---------------------------------------------------------------
# 2. SAHTE (MOCK) TELEMETRİ VERİLERİ
# ---------------------------------------------------------------
BATARYA_YUZDESI = 84      # %
DERINLIK = 4.5            # metre
MAKS_DERINLIK = 20.0      # metre
SICAKLIK = 38             # °C
MAKS_SICAKLIK = 80        # °C (çubuğun tam dolu olduğu değer)


# ---------------------------------------------------------------
# 3. ACİL DURDURMA FONKSİYONU
# ---------------------------------------------------------------
def acil_durdur():
    """Kill Switch butonuna basılınca terminale acil durum mesajı yazar."""
    print("ACİL DURUM: Tüm motorlar durduruldu!")


# ---------------------------------------------------------------
# 4. YARDIMCI FONKSİYON: Etiket + ilerleme çubuğu çifti oluşturur
# ---------------------------------------------------------------
def telemetri_satiri(ust_cerceve, metin, oran, renk):
    """Bir etiket ve altında ilerleme çubuğu oluşturur.

    metin : etiketin yazısı (örn. "Batarya Yüzdesi: %84")
    oran  : çubuğun doluluğu, 0.0 ile 1.0 arasında
    renk  : çubuğun rengi
    """
    etiket = ctk.CTkLabel(
        ust_cerceve, text=metin, font=("Arial", 16, "bold"), anchor="w"
    )
    etiket.pack(fill="x", padx=20, pady=(12, 2))

    cubuk = ctk.CTkProgressBar(ust_cerceve, progress_color=renk, height=14)
    cubuk.pack(fill="x", padx=20, pady=(0, 8))
    cubuk.set(oran)


# ---------------------------------------------------------------
# 5. ANA PENCERE
# ---------------------------------------------------------------
pencere = ctk.CTk()
pencere.title("M.E.T.E. GCS")
pencere.geometry("800x500")

# Başlık
baslik = ctk.CTkLabel(
    pencere, text="M.E.T.E. YER KONTROL İSTASYONU", font=("Arial", 22, "bold")
)
baslik.pack(pady=(20, 10))

# Telemetri paneli (CTkFrame ile düzenli bir bölüm)
panel = ctk.CTkFrame(pencere, corner_radius=12)
panel.pack(fill="x", padx=40, pady=10)

# Batarya
telemetri_satiri(
    panel,
    f"Batarya Yüzdesi: %{BATARYA_YUZDESI}",
    BATARYA_YUZDESI / 100,
    "#2DD4BF",   # turkuaz
)

# Derinlik
telemetri_satiri(
    panel,
    f"Derinlik: {DERINLIK} m / {MAKS_DERINLIK:.0f} m",
    DERINLIK / MAKS_DERINLIK,
    "#38BDF8",   # mavi
)

# Sıcaklık
telemetri_satiri(
    panel,
    f"Sistem Sıcaklığı: {SICAKLIK} °C",
    SICAKLIK / MAKS_SICAKLIK,
    "#F59E0B",   # turuncu
)

# ---------------------------------------------------------------
# 6. KILL SWITCH BUTONU (dikkat çekici kırmızı)
# ---------------------------------------------------------------
buton = ctk.CTkButton(
    pencere,
    text="SİSTEMİ DURDUR (KILL SWITCH)",
    fg_color="#E11D48",
    hover_color="#9F1239",
    font=("Arial", 16, "bold"),
    height=45,
    command=acil_durdur,
)
buton.pack(pady=24)

# ---------------------------------------------------------------
# 7. PENCEREYİ AÇIK TUT
# ---------------------------------------------------------------
pencere.mainloop()