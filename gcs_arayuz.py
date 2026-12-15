"""
M.E.T.E. Yazılım Ekibi - Proje 3: GCS (Yer Kontrol İstasyonu) Arayüz Prototipi
Kütüphane: CustomTkinter

Tasarım: Koyu tema (dark mode) zemin üzerinde toz pembe, bebek mavisi ve lila
pastel renkler; yıldız ve kurdele süslemeleri; bordo renkli Kill Switch.

Özellikler:
  - Derinlik, Batarya ve Sıcaklık için etiket + ilerleme çubuğu
  - Her saniye değişen sahte (mock) telemetri verisi
  - Terminale acil durum mesajı yazdıran "Sistemi Durdur (Kill Switch)" butonu

Çalıştırma:  python gcs_arayuz.py
"""

import random
import customtkinter as ctk

# ---------------------------------------------------------------
# 1. TEMA VE RENK PALETİ
# ---------------------------------------------------------------
ctk.set_appearance_mode("dark")      # Koyu tema

ZEMIN = "#1E1B2E"          # Koyu lacivert-mor ana zemin
PANEL = "#2A2540"          # Telemetri paneli zemini
CUBUK_ZEMIN = "#3D3760"    # İlerleme çubuğunun boş kısmı

TOZ_PEMBE = "#F2B8C6"      # Batarya
BEBEK_MAVISI = "#A9D6F5"   # Derinlik
LILA = "#C9A7EB"           # Sıcaklık
BORDO = "#800020"          # Kill Switch
BORDO_KOYU = "#5A0016"     # Kill Switch (üzerine gelince)

# ---------------------------------------------------------------
# 2. SAHTE (MOCK) TELEMETRİ BAŞLANGIÇ DEĞERLERİ
# ---------------------------------------------------------------
MAKS_DERINLIK = 20.0       # metre
MAKS_SICAKLIK = 80         # °C (çubuğun tam dolduğu değer)

veri = {
    "batarya": 84.0,       # %
    "derinlik": 4.5,       # metre
    "sicaklik": 38.0,      # °C
}
sistem_calisiyor = True    # Kill Switch'e basılınca False olur


# ---------------------------------------------------------------
# 3. ACİL DURDURMA FONKSİYONU
# ---------------------------------------------------------------
def acil_durdur():
    """Kill Switch'e basılınca terminale mesaj yazar ve veri akışını durdurur."""
    global sistem_calisiyor
    sistem_calisiyor = False
    print("ACİL DURUM: Tüm motorlar durduruldu!")
    durum_etiketi.configure(text="✦ SİSTEM DURDURULDU ✦", text_color=BORDO_KOYU)


# ---------------------------------------------------------------
# 4. YARDIMCI FONKSİYON: Etiket + ilerleme çubuğu çifti oluşturur
# ---------------------------------------------------------------
def telemetri_satiri(ust_cerceve, ilk_metin, renk):
    """Bir etiket ve altında ilerleme çubuğu oluşturur, ikisini döndürür."""
    etiket = ctk.CTkLabel(
        ust_cerceve, text=ilk_metin, font=("Arial", 17, "bold"),
        text_color=renk, anchor="w"
    )
    etiket.pack(fill="x", padx=24, pady=(14, 3))

    cubuk = ctk.CTkProgressBar(
        ust_cerceve, progress_color=renk, fg_color=CUBUK_ZEMIN, height=14
    )
    cubuk.pack(fill="x", padx=24, pady=(0, 10))
    return etiket, cubuk


# ---------------------------------------------------------------
# 5. ANA PENCERE VE SÜSLEMELER
# ---------------------------------------------------------------
pencere = ctk.CTk(fg_color=ZEMIN)
pencere.title("M.E.T.E. GCS")
pencere.geometry("520x680")

# Üst kurdele ve başlık
kurdele_ust = ctk.CTkLabel(pencere, text="🎀", font=("Arial", 34))
kurdele_ust.pack(pady=(18, 0))

baslik = ctk.CTkLabel(
    pencere, text="M.E.T.E. YER KONTROL İSTASYONU",
    font=("Arial", 21, "bold"), text_color=TOZ_PEMBE
)
baslik.pack(pady=(2, 0))

yildizlar_ust = ctk.CTkLabel(
    pencere, text="✦  ★  ✦  ★  ✦  ★  ✦",
    font=("Arial", 16), text_color=LILA
)
yildizlar_ust.pack(pady=(4, 8))

# Telemetri paneli (CTkFrame)
panel = ctk.CTkFrame(pencere, fg_color=PANEL, corner_radius=18)
panel.pack(fill="x", padx=34, pady=8)

lbl_batarya, bar_batarya = telemetri_satiri(panel, "", TOZ_PEMBE)
lbl_derinlik, bar_derinlik = telemetri_satiri(panel, "", BEBEK_MAVISI)
lbl_sicaklik, bar_sicaklik = telemetri_satiri(panel, "", LILA)

# Durum yazısı
durum_etiketi = ctk.CTkLabel(
    pencere, text="★ Sistem Aktif ★", font=("Arial", 14, "bold"),
    text_color=BEBEK_MAVISI
)
durum_etiketi.pack(pady=(14, 0))

# Kill Switch butonu (bordo)
buton = ctk.CTkButton(
    pencere,
    text="SİSTEMİ DURDUR (KILL SWITCH)",
    fg_color=BORDO,
    hover_color=BORDO_KOYU,
    text_color="white",
    font=("Arial", 16, "bold"),
    height=48,
    corner_radius=14,
    command=acil_durdur,   # Parantez yok: fonksiyon butona bağlanıyor
)
buton.pack(pady=(14, 8))

# Alt süsleme
yildizlar_alt = ctk.CTkLabel(
    pencere, text="✧ ˚ ✦ ˚ ✧ ˚ ✦ ˚ ✧",
    font=("Arial", 16), text_color=TOZ_PEMBE
)
yildizlar_alt.pack(pady=(6, 0))


# ---------------------------------------------------------------
# 6. EKRANI GÜNCELLEYEN FONKSİYON
# ---------------------------------------------------------------
def ekrani_guncelle():
    """Etiket ve çubukları güncel verilere göre yeniler."""
    lbl_batarya.configure(text=f"🎀 Batarya Yüzdesi: %{veri['batarya']:.0f}")
    bar_batarya.set(veri["batarya"] / 100)

    lbl_derinlik.configure(
        text=f"✦ Derinlik: {veri['derinlik']:.1f} m / {MAKS_DERINLIK:.0f} m"
    )
    bar_derinlik.set(veri["derinlik"] / MAKS_DERINLIK)

    lbl_sicaklik.configure(text=f"★ Sistem Sıcaklığı: {veri['sicaklik']:.0f} °C")
    bar_sicaklik.set(veri["sicaklik"] / MAKS_SICAKLIK)


def sahte_veri_uret():
    """Her saniye sahte telemetri üretir (arayüzü bloke etmeden after() ile)."""
    if sistem_calisiyor:
        # Batarya yavaşça azalır, derinlik ve sıcaklık küçük adımlarla değişir
        veri["batarya"] = max(0.0, veri["batarya"] - random.uniform(0.0, 0.4))
        veri["derinlik"] = min(
            MAKS_DERINLIK, max(0.0, veri["derinlik"] + random.uniform(-0.5, 0.5))
        )
        veri["sicaklik"] = min(
            MAKS_SICAKLIK, max(0.0, veri["sicaklik"] + random.uniform(-1.5, 1.5))
        )
        ekrani_guncelle()
        pencere.after(1000, sahte_veri_uret)   # 1 saniye sonra tekrar çağır


# ---------------------------------------------------------------
# 7. BAŞLAT
# ---------------------------------------------------------------
ekrani_guncelle()      # İlk değerleri ekrana yaz
sahte_veri_uret()      # Veri akışını başlat
pencere.mainloop()     # Pencereyi açık tut
