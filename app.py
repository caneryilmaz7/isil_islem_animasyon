import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from matplotlib.widgets import Button, RadioButtons, Slider

# Ders notlarından (Isıl İşlem Hataları & Boş 11) derlenen ısıl işlemler
ISLEMLER = {
    "Su Verme": {
        "tam_ad": "Su Verme Sertleştirmesi (Quenching)",
        "hedef_temp": 900,
        "bekleme_sure": 24.0,
        "faz": "Kritik soğuma hızı üzerinde martenzit; kafes çarpılması ve hacimsel büyüme oluşur.",
        "detay": (
            "Ani soğumada karbon difüzyonla ayrılamaz, sert ama gevrek martenzit oluşur; hacim artışı iç gerilme ve "
            "çatlama/çarpılma (DIN 17014) riski doğurur. Yüzeydeki tufal ısı akışını geciktirir. Su vermeden hemen sonra menevişlenmelidir."
        ),
    },
    "Normalizasyon": {
        "tam_ad": "Normalizasyon (Normalize Tavı)",
        "hedef_temp": 870,
        "bekleme_sure": 24.0,
        "faz": "Ac3/Acm + 40-50 °C'den sakin havada soğutma; ince taneli homojen yapı / ince perlit.",
        "detay": (
            "Yumuşatma tavına göre daha sık/ince perlit sayesinde mukavemet ve sertlik artar; ötektoid üstü çeliklerde "
            "karbür/sementit ağı parçalanır. Kesit farkı olan parçalarda çarpılmaya dikkat edilmelidir."
        ),
    },
    "Menevişleme": {
        "tam_ad": "Menevişleme (Tempering)",
        "hedef_temp": 420,
        "bekleme_sure": 26.0,
        "faz": "Ac1 altında (150-450 °C) martenzit gevrekliği ve iç gerilme azalır, tokluk/süneklik artar.",
        "detay": (
            "Sıcaklık arttıkça (200-425 °C) tokluk ve süneklik artar, sertlik/mukavemet düşer; <205 °C yüksek sertlik, "
            ">425 °C yüksek tokluk içindir. Kalıntı gerilmeler 205 °C'de büyük ölçüde, 480 °C'de tamamen kalkar. Meneviş kırılganlığına dikkat!"
        ),
    },
    "Yumuşatma Tavı": {
        "tam_ad": "Tavlama / Yumuşatma Tavı",
        "hedef_temp": 850,
        "bekleme_sure": 32.0,
        "faz": "Ötektoid altı Ac3 üstü, üstü Ac1 üstü tavlanıp fırında çok yavaş soğutulur.",
        "detay": (
            "Yavaş soğuma ve tane/yapı düzenlemesi ile sertlik düşer, talaş kaldırma ve soğuk şekillendirme kolaylaşır. "
            "Ötektoid üstü çeliklerde tane sınırındaki sementit ağı talaşlı işlemeyi zorlaştırabilir."
        ),
    },
    "Küreselleştirme": {
        "tam_ad": "Küreselleştirme Tavı",
        "hedef_temp": 700,
        "bekleme_sure": 34.0,
        "faz": "Ac1 civarında uzun/salınımlı tavlama ve yavaş soğuma ile küresel karbürler oluşur.",
        "detay": (
            "Ferritik matris içinde küresel karbürler sünekliği ve talaşlı işlenebilirliği artırır. Gereğinden uzun "
            "bekletilirse sementit birleşip uzayabilir ve işlenebilirliği olumsuz etkileyebilir."
        ),
    },
    "Gerilim Giderme": {
        "tam_ad": "Gerilim Giderme Tavı / Ara Tavı",
        "hedef_temp": 600,
        "bekleme_sure": 22.0,
        "faz": "Kritik sıcaklık altında (540-650 °C; ara tavı 550-680 °C) faz dönüşümsüz gerilme azaltma.",
        "detay": (
            "Döküm, kaynak ve soğuk şekil verme kaynaklı kalıntı gerilmeleri düşürür. Soğuk şekil verilmiş veya "
            "ince-kalın kesitli parçalar çarpılmayı önlemek için kontrollü/yavaş ısıtılmalıdır."
        ),
    },
    "Martemperleme": {
        "tam_ad": "Martemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 26.0,
        "faz": "Östenitleme -> Ms hemen üstü banyoda kesit sıcaklığı eşitlenir -> su verme ile martenzit.",
        "detay": (
            "Soğuma büzülmesi ile martenzit dönüşüm genleşmesini ayırarak büyük veya farklı kesitli parçalarda "
            "su verme çatlamasını önler ve kesit boyunca daha dengeli sertleşme sağlar."
        ),
    },
    "Ostemperleme": {
        "tam_ad": "Ostemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 28.0,
        "faz": "Östenitleme -> Ms üstü kurşun/tuz banyosunda dönüşüm tamamlanana kadar bekletme -> hava.",
        "detay": (
            "Banyoda izotermal dönüşüm tamamlandıktan sonra havada soğutulur. Tuz banyoları korozif olabileceğinden "
            "banyo temizliği ve işlem sonrası parça temizliğine dikkat edilmelidir."
        ),
    },
    "Sementasyon": {
        "tam_ad": "Sementasyon (Yüzey Sertleştirme)",
        "hedef_temp": 910,
        "bekleme_sure": 30.0,
        "faz": "850-950 °C'de CO ortamında düşük karbonlu çeliğin yüzeyine karbon difüzyonu.",
        "detay": (
            "Yüzeyde sert kabuk, iç kısımda tokluk hedeflenir. Atmosfer düşük karbonluysa dekarbürizasyon "
            "(düşük sertlik, beyaz ferrit, çatlama riski), aşırı yüksekse karbürizasyon (artık ostenit) oluşur."
        ),
    },
}

ORTAMLAR = {
    "Tuzlu Su": {"hiz": 0.11, "renk": "#38bdf8", "not": "Çok yüksek soğuma şiddeti; çatlama ve çarpılma riski yüksektir."},
    "Musluk Suyu": {"hiz": 0.085, "renk": "#0ea5e9", "not": "Yüksek soğuma hızı; düşük sıcaklıklarda da devam ederse çarpılma yapabilir."},
    "Yağ-Su Karışımı": {"hiz": 0.062, "renk": "#2dd4bf", "not": "Su ile yağ arasında orta-yüksek soğuma şiddeti sağlar."},
    "Yağ": {"hiz": 0.045, "renk": "#f59e0b", "not": "Dengeli soğutma; su banyosuna göre daha düşük çarpılma/çatlama riski verir."},
    "Sıvı Tuz": {"hiz": 0.038, "renk": "#e879f9", "not": "İzotermal/kademeli banyo soğutması; tuz kalıntısı korozyonuna dikkat."},
    "Hava": {"hiz": 0.022, "renk": "#94a3b8", "not": "Sakin havada orta/düşük soğuma hızı; ince perlit ve homojen yapı sağlar."},
    "Fırın (Çok Yavaş)": {"hiz": 0.010, "renk": "#fb923c", "not": "Çok yavaş soğuma; difüzyona zaman tanır, sertliği düşürür ve yumuşatır."},
}

CELIKLER = {
    "Ötektoid Altı (%C < 0.8)": "Ac3 + 40-60 °C üstünde östenitlenir; Ac3 altında yumuşak bölgeler kalır.",
    "Ötektoid Üstü (%C > 0.8)": "Ac1 - Acm arasında değerlendirilir; sementit/karbür ağı ve işlenebilirlik kritiktir.",
}

GOREVLER = [
    {"baslik": "Görev 1: Martenzitik Sertleştirme", "hedef": "Su Verme", "ortamlar": ["Tuzlu Su", "Musluk Suyu", "Yağ"], "puan": 100},
    {"baslik": "Görev 2: Talaşlı İşleme İçin Yumuşatma", "hedef": "Yumuşatma Tavı", "ortamlar": ["Fırın (Çok Yavaş)"], "puan": 100},
    {"baslik": "Görev 3: Karbürleri Küreselleştirme", "hedef": "Küreselleştirme", "ortamlar": ["Fırın (Çok Yavaş)"], "puan": 120},
    {"baslik": "Görev 4: Gevrekliği Giderme", "hedef": "Menevişleme", "ortamlar": ["Hava", "Yağ"], "puan": 100},
    {"baslik": "Görev 5: Yüzey Karbon Zenginleştirme", "hedef": "Sementasyon", "ortamlar": ["Yağ", "Tuzlu Su"], "puan": 120},
]

# Düzensiz ham madde (kütük) koordinatları (merkezi (0, 0) civarında)
HAM_KUTUK_BASE = np.array([
    [-0.95, 0.85],
    [-0.35, 1.05],
    [0.25, 0.92],
    [0.92, 1.02],
    [1.05, 0.30],
    [0.85, -0.35],
    [0.98, -0.95],
    [0.20, -1.05],
    [-0.45, -0.88],
    [-1.02, -0.30],
])


def sicaklik_rengi(T):
    oran = np.clip((T - 25.0) / 925.0, 0.0, 1.0)
    r = 0.45 + 0.55 * min(1.0, oran * 1.4)
    g = 0.48 * (1 - oran) + 0.65 * (oran ** 1.8)
    b = 0.52 * (1 - oran) + 0.10 * (oran ** 2.5)
    return (r, g, b)


plt.rcParams["figure.facecolor"] = "#0f172a"
plt.rcParams["axes.facecolor"] = "#1e293b"
plt.rcParams["text.color"] = "#f1f5f9"
plt.rcParams["axes.labelcolor"] = "#cbd5e1"
plt.rcParams["xtick.color"] = "#94a3b8"
plt.rcParams["ytick.color"] = "#94a3b8"

fig = plt.figure(figsize=(16, 8.6))
fig.canvas.manager.set_window_title("Isıl İşlem Simülatörü — Fırın, Soğutma Onayı ve Görev Modu")

# Sol: Seçim Panelleri
ax_rad_celik = fig.add_axes([0.015, 0.74, 0.185, 0.16])
ax_rad_islem = fig.add_axes([0.015, 0.36, 0.185, 0.35])
ax_rad_ortam = fig.add_axes([0.015, 0.06, 0.185, 0.27])

rad_celik = RadioButtons(ax_rad_celik, list(CELIKLER.keys()))
rad_islem = RadioButtons(ax_rad_islem, list(ISLEMLER.keys()))
rad_ortam = RadioButtons(ax_rad_ortam, list(ORTAMLAR.keys()))

for rb in (rad_celik, rad_islem, rad_ortam):
    for lbl in rb.labels:
        lbl.set_fontsize(7.8)
        lbl.set_color("#f8fafc")

# Orta Üst: Ayrı Fırın ve Soğutma Haznesi Görseli (Akıcı 2D)
ax_sim = fig.add_axes([0.22, 0.43, 0.36, 0.48])
ax_sim.set_xlim(0, 10)
ax_sim.set_ylim(0, 10)
ax_sim.set_xticks([])
ax_sim.set_yticks([])
ax_sim.set_title("Fırın ve Soğutma Ortamı Hücresi", fontsize=10.5, fontweight="bold")

# Isıtma Fırını (Üst Bölme)
firin_dis = FancyBboxPatch(
    (1.2, 5.4), 7.6, 3.8, boxstyle="round,pad=0.12",
    facecolor="#291d18", edgecolor="#f97316", linewidth=2.2
)
ax_sim.add_patch(firin_dis)
ax_sim.text(1.5, 8.85, "ISITMA FIRINI (Östenitleme / Tav)", fontsize=8.5, fontweight="bold", color="#fdba74")
rezistans_sol = ax_sim.plot([1.6, 1.6], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8)[0]
rezistans_sag = ax_sim.plot([8.4, 8.4], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8)[0]

# Soğutma Haznesi (Alt Bölme)
banyo_kutu = Rectangle((1.2, 0.9), 7.6, 3.2, facecolor="#38bdf8", edgecolor="#94a3b8", linewidth=2, alpha=0.32)
ax_sim.add_patch(banyo_kutu)
txt_banyo_etiket = ax_sim.text(1.5, 3.75, "SOĞUTMA ORTAMI", fontsize=8.5, fontweight="bold", color="#e2e8f0")

# Düzensiz Ham Madde (Kütük)
kutuk_poly = Polygon(HAM_KUTUK_BASE + np.array([5.0, 7.1]), closed=True, facecolor="#64748b", edgecolor="#f8fafc", linewidth=1.6)
ax_sim.add_patch(kutuk_poly)
txt_durum_kutu = ax_sim.text(5.0, 0.3, "", fontsize=9, ha="center", fontweight="bold", color="#fef08a")

# Sağ Üst: Zaman-Sıcaklık Grafiği
ax_graf = fig.add_axes([0.61, 0.43, 0.37, 0.48])
cizgi_graf, = ax_graf.plot([], [], color="#f97316", linewidth=2.5)
nokta_graf, = ax_graf.plot([], [], "o", color="#fef08a", markersize=8, markeredgecolor="#ea580c")
ax_graf.set_title("Zaman - Sıcaklık Çevrim Eğrisi (T-t)", fontsize=10.5, fontweight="bold")
ax_graf.set_xlabel("Zaman (t)")
ax_graf.set_ylabel("Sıcaklık (°C)")
ax_graf.set_xlim(0, 120)
ax_graf.set_ylim(0, 1050)
ax_graf.grid(True, linestyle=":", alpha=0.35)

# Kontrol Butonları ve Hız Kaydırıcısı
ax_btn_onay = fig.add_axes([0.22, 0.34, 0.16, 0.055])
ax_btn_durdur = fig.add_axes([0.39, 0.34, 0.09, 0.055])
ax_btn_sifirla = fig.add_axes([0.49, 0.34, 0.09, 0.055])
ax_btn_oyun = fig.add_axes([0.61, 0.34, 0.13, 0.055])
ax_slider_hiz = fig.add_axes([0.77, 0.355, 0.20, 0.025])

btn_onay = Button(ax_btn_onay, "Soğutmaya Geç (Onayla)", color="#059669", hovercolor="#047857")
btn_durdur = Button(ax_btn_durdur, "Durdur", color="#334155", hovercolor="#475569")
btn_sifirla = Button(ax_btn_sifirla, "Sıfırla", color="#334155", hovercolor="#475569")
btn_oyun = Button(ax_btn_oyun, "Görev Modu: Aç", color="#0284c7", hovercolor="#0369a1")
slider_hiz = Slider(ax_slider_hiz, "Hız", 0.2, 2.5, valinit=0.6, valstep=0.1)

for b in (btn_onay, btn_durdur, btn_sifirla, btn_oyun):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8)

# Alt Bilgi Paneli: PDF Detayları + Ani vs. Yavaş Soğutma
txt_bilgi = fig.text(
    0.22, 0.04, "", fontsize=8.4, color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.55", facecolor="#1e293b", edgecolor="#334155")
)

durum = {
    "durduruldu": False,
    "sogutma_onaylandi": False,
    "oyun_aktif": False,
    "gorev_idx": 0,
    "puan": 0,
    "gorev_tamamlandi": False,
    "t": 0.0,
    "bekleme_sayac": 0.0,
    "t_liste": [0.0],
    "T_liste": [25.0],
    "safha": "Isıtma",
}


def aktif_secimler():
    return rad_celik.value_selected, rad_islem.value_selected, rad_ortam.value_selected


def sifirla(_=None):
    durum["t"] = 0.0
    durum["bekleme_sayac"] = 0.0
    durum["sogutma_onaylandi"] = False
    durum["gorev_tamamlandi"] = False
    durum["t_liste"] = [0.0]
    durum["T_liste"] = [25.0]
    durum["safha"] = "Isıtma"
    btn_onay.ax.set_facecolor("#059669")
    cizgi_graf.set_data([], [])
    nokta_graf.set_data([], [])
    ax_graf.set_xlim(0, 120)


def sogutmaya_gec(_=None):
    if durum["safha"] in ("Bekleme", "Onay Bekleniyor"):
        durum["sogutma_onaylandi"] = True
        durum["safha"] = "Soğutma"


def durdur_degistir(_):
    durum["durduruldu"] = not durum["durduruldu"]
    btn_durdur.label.set_text("Devam Et" if durum["durduruldu"] else "Durdur")


def oyun_degistir(_):
    durum["oyun_aktif"] = not durum["oyun_aktif"]
    durum["gorev_tamamlandi"] = False
    btn_oyun.label.set_text("Görev Modu: Kapat" if durum["oyun_aktif"] else "Görev Modu: Aç")
    if durum["oyun_aktif"]:
        durum["gorev_idx"] = random.randrange(len(GOREVLER))
    sifirla()


def gorev_kontrol():
    if not durum["oyun_aktif"] or durum["gorev_tamamlandi"]:
        return
    _, islem_sec, ortam_sec = aktif_secimler()
    g = GOREVLER[durum["gorev_idx"]]
    if islem_sec == g["hedef"] and ortam_sec in g["ortamlar"]:
        durum["puan"] += g["puan"]
        durum["gorev_tamamlandi"] = True


def guncelle(_):
    celik_sec, islem_sec, ortam_sec = aktif_secimler()
    islem = ISLEMLER[islem_sec]
    ortam = ORTAMLAR[ortam_sec]
    hedef_T = islem["hedef_temp"]
    T_onceki = durum["T_liste"][-1]

    if not durum["durduruldu"]:
        adim = slider_hiz.val * 0.55

        if durum["safha"] == "Isıtma":
            durum["t"] += adim
            T_yeni = min(hedef_T, T_onceki + 16.0 * adim)
            if T_yeni >= hedef_T - 0.5:
                durum["safha"] = "Bekleme"
                durum["bekleme_sayac"] = 0.0
        elif durum["safha"] == "Bekleme":
            durum["t"] += adim
            durum["bekleme_sayac"] += adim
            T_yeni = hedef_T
            if durum["sogutma_onaylandi"]:
                durum["safha"] = "Soğutma"
            elif durum["bekleme_sayac"] >= islem["bekleme_sure"]:
                durum["safha"] = "Onay Bekleniyor"
        elif durum["safha"] == "Onay Bekleniyor":
            T_yeni = hedef_T
            if durum["sogutma_onaylandi"]:
                durum["safha"] = "Soğutma"
        else:  # Soğutma
            durum["t"] += adim
            T_yeni = max(25.0, T_onceki - (T_onceki - 25.0) * ortam["hiz"] * adim * 1.35 - 2.5 * adim)
            if T_yeni <= 26.0:
                gorev_kontrol()
                if durum["oyun_aktif"] and durum["gorev_tamamlandi"]:
                    durum["gorev_idx"] = (durum["gorev_idx"] + 1) % len(GOREVLER)
                sifirla()
                return

        durum["t_liste"].append(durum["t"])
        durum["T_liste"].append(T_yeni)

    T_simdi = durum["T_liste"][-1]

    # Onay butonu vurgu rengi
    if durum["safha"] == "Onay Bekleniyor":
        btn_onay.ax.set_facecolor("#d97706")
    elif durum["safha"] == "Bekleme":
        btn_onay.ax.set_facecolor("#059669")
    else:
        btn_onay.ax.set_facecolor("#334155")

    # Ham kütüğü fırından soğutma haznesine taşı
    if durum["safha"] == "Soğutma":
        merkez = np.array([5.0, 2.5])
    else:
        merkez = np.array([5.0, 7.1])

    kutuk_poly.set_xy(HAM_KUTUK_BASE + merkez)
    kutuk_poly.set_facecolor(sicaklik_rengi(T_simdi))
    banyo_kutu.set_facecolor(ortam["renk"])
    txt_banyo_etiket.set_text(f"SOĞUTMA ORTAMI: {ortam_sec}")

    isi_alpha = np.clip((T_simdi - 25.0) / 850.0, 0.2, 1.0)
    rezistans_sol.set_alpha(isi_alpha)
    rezistans_sag.set_alpha(isi_alpha)

    if durum["safha"] == "Onay Bekleniyor":
        txt_durum_kutu.set_text(f"{T_simdi:.0f} °C — Bekleme bitti! 'Soğutmaya Geç (Onayla)' butonuna bas.")
    else:
        txt_durum_kutu.set_text(f"Parça Sıcaklığı: {T_simdi:.0f} °C  |  Safha: {durum['safha']}")

    # Grafik güncellemesi
    cizgi_graf.set_data(durum["t_liste"], durum["T_liste"])
    nokta_graf.set_data([durum["t_liste"][-1]], [T_simdi])
    ax_graf.set_xlim(0, max(120, durum["t"] + 12))

    gorev_satiri = ""
    if durum["oyun_aktif"]:
        g = GOREVLER[durum["gorev_idx"]]
        sonuc = "TAMAMLANDI (+Puan)" if durum["gorev_tamamlandi"] else "Hedef bekleniyor..."
        gorev_satiri = (
            f"\n[OYUN | Puan: {durum['puan']}] {g['baslik']} -> İşlem: {g['hedef']} | "
            f"Ortam: {', '.join(g['ortamlar'])} ({sonuc})"
        )

    txt_bilgi.set_text(
        f"Çelik: {celik_sec} — {CELIKLER[celik_sec]}\n"
        f"İşlem ({islem['tam_ad']}): {islem['faz']}\n"
        f"Ders Notu Detayı: {islem['detay']}\n"
        f"Seçili Ortam ({ortam_sec}): {ortam['not']}\n"
        f"Ani Soğutma vs. Yavaş Soğutma: Ani soğutma difüzyonu kısıtlayıp martenzit/sertlik ve iç gerilme/çatlama riskini artırır; "
        f"yavaş soğutma (fırın/sakin hava) difüzyon ve yapı dönüşümüne zaman vererek sünekliği/işlenebilirliği korur ve çarpılmayı azaltır.{gorev_satiri}"
    )


rad_celik.on_clicked(sifirla)
rad_islem.on_clicked(sifirla)
rad_ortam.on_clicked(sifirla)
btn_onay.on_clicked(sogutmaya_gec)
btn_durdur.on_clicked(durdur_degistir)
btn_sifirla.on_clicked(sifirla)
btn_oyun.on_clicked(oyun_degistir)

sifirla()
ani = FuncAnimation(fig, guncelle, interval=40, blit=False, cache_frame_data=False)
plt.show()