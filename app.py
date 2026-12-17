import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from matplotlib.widgets import Button, RadioButtons, Slider

# Ders notlarından (Isıl İşlem Hataları & Boş 11) derlenen işlemler ve kıyaslama matrisi
ISLEMLER = {
    "Su Verme": {
        "tam_ad": "Su Verme Sertleştirmesi (Quenching)",
        "hedef_temp": 900,
        "bekleme_sure": 24.0,
        "ideal_ortamlar": ["Tuzlu Su", "Musluk Suyu", "Yağ"],
        "riskli_ortamlar": ["Yağ-Su Karışımı", "Sıvı Tuz"],
        "neden_ideal": "Martenzit oluşumu için kritik soğuma hızının üstüne çıkılmalı; karbon difüzyonla ayrılmaya vakit bulamamalıdır.",
        "yanlis_yaparsak": "Hava veya Fırın gibi yavaş ortamda soğutursan martenzit oluşmaz, yapı perlit/ferrit kalır ve istenen yüksek sertlik elde edilemez.",
    },
    "Normalizasyon": {
        "tam_ad": "Normalizasyon (Normalize Tavı)",
        "hedef_temp": 870,
        "bekleme_sure": 24.0,
        "ideal_ortamlar": ["Hava"],
        "riskli_ortamlar": ["Yağ", "Fırın (Çok Yavaş)"],
        "neden_ideal": "Fırın dışında sakin havada soğutma, ince perlit ve homojen tane yapısı verir; ötektoid üstünde karbür ağını parçalar.",
        "yanlis_yaparsak": "Suda soğutursan parça martenzit olup gevrer ve çatlar; fırında soğutursan taneler kaba kalır, dayanım düşer.",
    },
    "Menevişleme": {
        "tam_ad": "Menevişleme (Tempering)",
        "hedef_temp": 420,
        "bekleme_sure": 26.0,
        "ideal_ortamlar": ["Hava", "Yağ"],
        "riskli_ortamlar": ["Musluk Suyu", "Fırın (Çok Yavaş)"],
        "neden_ideal": "Ac1 altında (150-450 °C) yapı dönüşümü olmaz; amaç kalıntı gerilmeyi gidermek ve tokluğu artırmaktır.",
        "yanlis_yaparsak": "Bazı çeliklerde yavaş soğutma 'meneviş kırılganlığına' (darbe dayanımı düşüşüne) yol açabilir; gereğinden yüksek sıcaklık sertliği aşırı düşürür.",
    },
    "Yumuşatma Tavı": {
        "tam_ad": "Tavlama / Yumuşatma Tavı",
        "hedef_temp": 850,
        "bekleme_sure": 32.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)"],
        "riskli_ortamlar": ["Hava"],
        "neden_ideal": "Fırın içinde çok yavaş soğutma, karbonun difüzyonuna tam izin vererek sertliği düşürür ve talaşlı işlemeyi kolaylaştırır.",
        "yanlis_yaparsak": "Su veya yağda soğutursan yumuşama yerine sertleşme (martenzit) ve çatlama/çarpılma oluşur; kesici takım kırılır.",
    },
    "Küreselleştirme": {
        "tam_ad": "Küreselleştirme Tavı",
        "hedef_temp": 700,
        "bekleme_sure": 34.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)"],
        "riskli_ortamlar": ["Hava"],
        "neden_ideal": "Ac1 civarında uzun/salınımlı tavlama ve yavaş soğutma karbürleri küresel şekle sokarak maksimum süneklik sağlar.",
        "yanlis_yaparsak": "Hızlı soğutursan küresel karbür yapısı bozulur, iç gerilme artar ve yüksek karbonlu çeliğin işlenebilirliği kaybolur.",
    },
    "Gerilim Giderme": {
        "tam_ad": "Gerilim Giderme / Ara Tavı",
        "hedef_temp": 600,
        "bekleme_sure": 22.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)", "Hava"],
        "riskli_ortamlar": ["Yağ"],
        "neden_ideal": "Faz dönüşümü olmadan (540-650 °C) döküm, kaynak ve soğuk şekil verme gerilmelerini güvenli şekilde azaltır.",
        "yanlis_yaparsak": "Suda veya tuzlu suda ani soğutursan var olan gerilmeyi gidermek yerine yeni ısıl şok ve çarpılma (DIN 17014) üretirsin.",
    },
    "Martemperleme": {
        "tam_ad": "Martemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 26.0,
        "ideal_ortamlar": ["Sıvı Tuz", "Yağ-Su Karışımı"],
        "riskli_ortamlar": ["Yağ", "Musluk Suyu"],
        "neden_ideal": "Ms üstündeki tuz/kurşun banyosu kesit sıcaklığını eşitler; büzülme ile martenzit genleşmesini ayırıp çatlamayı önler.",
        "yanlis_yaparsak": "Doğrudan tuzlu suya atarsan ince ve kalın kesitler farklı hızda soğur, parça çarpılır veya çatlar.",
    },
    "Ostemperleme": {
        "tam_ad": "Ostemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 28.0,
        "ideal_ortamlar": ["Sıvı Tuz"],
        "riskli_ortamlar": ["Hava", "Yağ"],
        "neden_ideal": "Ms üstü banyoda izotermal dönüşüm tamamlanıp havada soğutularak çatlama olmadan dengeli sertlik-tokluk alınır.",
        "yanlis_yaparsak": "Suda soğutursan izotermal dönüşüm gerçekleşmeden gevrek martenzit oluşur; tuz banyosu sonrası temizlik ihmal edilirse korozyon olur.",
    },
    "Sementasyon": {
        "tam_ad": "Sementasyon (Yüzey Sertleştirme)",
        "hedef_temp": 910,
        "bekleme_sure": 30.0,
        "ideal_ortamlar": ["Yağ", "Tuzlu Su", "Musluk Suyu"],
        "riskli_ortamlar": ["Hava", "Sıvı Tuz"],
        "neden_ideal": "CO ortamında (850-950 °C) yüzeye karbon difüzyonu sonrası hızlı soğutma ile sert dış kabuk, tok iç çekirdek elde edilir.",
        "yanlis_yaparsak": "Fırında yavaş soğutursan yüzey sertleşmez. Atmosfer düşük karbonluysa dekarbürizasyon, aşırı yüksekse artık ostenit oluşur.",
    },
}

ORTAMLAR = {
    "Tuzlu Su": {"hiz": 0.11, "renk": "#38bdf8", "not": "En şiddetli soğuma. Çatlama/çarpılma riski en yüksektir."},
    "Musluk Suyu": {"hiz": 0.085, "renk": "#0ea5e9", "not": "Hızlı soğuma. Karbonlu çeliklerde sertleştirme için etkilidir."},
    "Yağ-Su Karışımı": {"hiz": 0.062, "renk": "#2dd4bf", "not": "Orta-hızlı soğuma şiddeti."},
    "Yağ": {"hiz": 0.045, "renk": "#f59e0b", "not": "Dengeli soğutma. Suya göre çatlama ve çarpılmayı azaltır."},
    "Sıvı Tuz": {"hiz": 0.038, "renk": "#e879f9", "not": "Kademeli/izotermal banyo soğutması. Tuz kalıntısı korozyon yapabilir."},
    "Hava": {"hiz": 0.022, "renk": "#94a3b8", "not": "Sakin havada orta-yavaş soğuma (Normalizasyon / Menevişleme)."},
    "Fırın (Çok Yavaş)": {"hiz": 0.010, "renk": "#fb923c", "not": "En yavaş soğuma. Difüzyona tam zaman tanır (Yumuşatma)."},
}

CELIKLER = {
    "Ötektoid Altı (%C < 0.8)": "Ac3 + 40-60 °C üstünde östenitlenir; Ac3 altı yumuşak bölge bırakır.",
    "Ötektoid Üstü (%C > 0.8)": "Ac1 - Acm arasında değerlendirilir; karbür/sementit ağına dikkat.",
}

GOREVLER = [
    {"baslik": "Görev 1: Yüksek Sertlik (Martenzit)", "hedef": "Su Verme", "ortamlar": ["Tuzlu Su", "Musluk Suyu", "Yağ"], "puan": 100},
    {"baslik": "Görev 2: Talaşlı İşleme Hazırlığı", "hedef": "Yumuşatma Tavı", "ortamlar": ["Fırın (Çok Yavaş)"], "puan": 100},
    {"baslik": "Görev 3: Küresel Karbür / Maksimum Süneklik", "hedef": "Küreselleştirme", "ortamlar": ["Fırın (Çok Yavaş)"], "puan": 120},
    {"baslik": "Görev 4: Gevrekliği Al / Tokluk Artır", "hedef": "Menevişleme", "ortamlar": ["Hava", "Yağ"], "puan": 100},
    {"baslik": "Görev 5: Çatlamasız Kademeli Sertleştirme", "hedef": "Martemperleme", "ortamlar": ["Sıvı Tuz", "Yağ-Su Karışımı"], "puan": 150},
]

HAM_KUTUK_BASE = np.array([
    [-0.95, 0.85], [-0.35, 1.05], [0.25, 0.92], [0.92, 1.02], [1.05, 0.30],
    [0.85, -0.35], [0.98, -0.95], [0.20, -1.05], [-0.45, -0.88], [-1.02, -0.30],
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
fig.canvas.manager.set_window_title("Isıl İşlem Karar ve Kıyaslama Simülatörü")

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

# Orta Üst: Fırın ve Soğutma Haznesi
ax_sim = fig.add_axes([0.22, 0.43, 0.36, 0.48])
ax_sim.set_xlim(0, 10)
ax_sim.set_ylim(0, 10)
ax_sim.set_xticks([])
ax_sim.set_yticks([])
ax_sim.set_title("Fırın ve Soğutma Ortamı Hücresi", fontsize=10.5, fontweight="bold")

firin_dis = FancyBboxPatch(
    (1.2, 5.4), 7.6, 3.8, boxstyle="round,pad=0.12",
    facecolor="#291d18", edgecolor="#f97316", linewidth=2.2
)
ax_sim.add_patch(firin_dis)
ax_sim.text(1.5, 8.85, "ISITMA FIRINI (Östenitleme / Tav)", fontsize=8.5, fontweight="bold", color="#fdba74")
rezistans_sol = ax_sim.plot([1.6, 1.6], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8)[0]
rezistans_sag = ax_sim.plot([8.4, 8.4], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8)[0]

banyo_kutu = Rectangle((1.2, 0.9), 7.6, 3.2, facecolor="#38bdf8", edgecolor="#94a3b8", linewidth=2, alpha=0.32)
ax_sim.add_patch(banyo_kutu)
txt_banyo_etiket = ax_sim.text(1.5, 3.75, "SOĞUTMA ORTAMI", fontsize=8.5, fontweight="bold", color="#e2e8f0")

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

# Kontrol Butonları
ax_btn_onay = fig.add_axes([0.22, 0.34, 0.16, 0.055])
ax_btn_durdur = fig.add_axes([0.39, 0.34, 0.09, 0.055])
ax_btn_sifirla = fig.add_axes([0.49, 0.34, 0.09, 0.055])
ax_btn_oyun = fig.add_axes([0.61, 0.34, 0.13, 0.055])
ax_slider_hiz = fig.add_axes([0.77, 0.355, 0.20, 0.025])

btn_onay = Button(ax_btn_onay, "Soğutmaya Geç (Onayla)", color="#059669", hovercolor="#047857")
btn_durdur = Button(ax_btn_durdur, "Durdur", color="#334155", hovercolor="#475569")
btn_sifirla = Button(ax_btn_sifirla, "Sıfırla", color="#334155", hovercolor="#475569")
btn_oyun = Button(ax_btn_oyun, "Görev Modu: Aç", color="#0284c7", hovercolor="#0369a1")
slider_hiz = Slider(ax_slider_hiz, "Hız", 0.2, 2.5, valinit=0.7, valstep=0.1)

for b in (btn_onay, btn_durdur, btn_sifirla, btn_oyun):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8)

# Alt Mühendislik Kıyaslama & Karar Paneli (Sadece değişiklikte güncellenir -> sıfır kasma!)
txt_karar = fig.text(
    0.22, 0.245, "", fontsize=9.2, fontweight="bold", color="#4ade80",
    bbox=dict(boxstyle="round,pad=0.4", facecolor="#064e3b", edgecolor="#10b981")
)
txt_bilgi = fig.text(
    0.22, 0.035, "", fontsize=8.4, color="#e2e8f0",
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
    "graf_max_x": 120.0,
    "son_safha": "",
}


def aktif_secimler():
    return rad_celik.value_selected, rad_islem.value_selected, rad_ortam.value_selected


def bilgi_panelini_guncelle():
    """Sadece seçim veya görev değiştiğinde çağrılır (performans için kritik)."""
    celik_sec, islem_sec, ortam_sec = aktif_secimler()
    islem = ISLEMLER[islem_sec]
    ortam = ORTAMLAR[ortam_sec]

    banyo_kutu.set_facecolor(ortam["renk"])
    txt_banyo_etiket.set_text(f"SOĞUTMA ORTAMI: {ortam_sec}")

    if ortam_sec in islem["ideal_ortamlar"]:
        karar_baslik = f"DOĞRU MÜHENDİSLİK SEÇİMİ: {islem_sec} + {ortam_sec} (İdeal Kombinasyon)"
        txt_karar.set_color("#86efac")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.4", facecolor="#064e3b", edgecolor="#10b981"))
    elif ortam_sec in islem["riskli_ortamlar"]:
        karar_baslik = f"RİSKLİ / SINIRDA SEÇİM: {islem_sec} + {ortam_sec} (İdeal: {', '.join(islem['ideal_ortamlar'])})"
        txt_karar.set_color("#fde047")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.4", facecolor="#451a03", edgecolor="#f59e0b"))
    else:
        karar_baslik = f"HATALI SEÇİM: {islem_sec} için {ortam_sec} uygun değil! (İdeal: {', '.join(islem['ideal_ortamlar'])})"
        txt_karar.set_color("#fca5a5")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.4", facecolor="#450a0a", edgecolor="#ef4444"))

    txt_karar.set_text(karar_baslik)

    gorev_satiri = ""
    if durum["oyun_aktif"]:
        g = GOREVLER[durum["gorev_idx"]]
        sonuc = "TAMAMLANDI (+Puan)" if durum["gorev_tamamlandi"] else "Doğru işlem + ortam bekleniyor..."
        gorev_satiri = f"\n[OYUN | Puan: {durum['puan']}] {g['baslik']} -> {sonuc}"

    txt_bilgi.set_text(
        f"Çelik ({celik_sec}): {CELIKLER[celik_sec]}\n"
        f"Neden İdeal Ortam ({', '.join(islem['ideal_ortamlar'])})? {islem['neden_ideal']}\n"
        f"Yanlış Ortamla Yaparsak Ne Olur? {islem['yanlis_yaparsak']}\n"
        f"Seçtiğin Ortamın Özelliği ({ortam_sec}): {ortam['not']}{gorev_satiri}"
    )


def sifirla(_=None):
    durum["t"] = 0.0
    durum["bekleme_sayac"] = 0.0
    durum["sogutma_onaylandi"] = False
    durum["gorev_tamamlandi"] = False
    durum["t_liste"] = [0.0]
    durum["T_liste"] = [25.0]
    durum["safha"] = "Isıtma"
    durum["son_safha"] = ""
    durum["graf_max_x"] = 120.0
    cizgi_graf.set_data([], [])
    nokta_graf.set_data([], [])
    ax_graf.set_xlim(0, 120)
    bilgi_panelini_guncelle()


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
    _, islem_sec, ortam_sec = aktif_secimler()
    islem = ISLEMLER[islem_sec]
    ortam = ORTAMLAR[ortam_sec]
    hedef_T = islem["hedef_temp"]
    T_onceki = durum["T_liste"][-1]

    if not durum["durduruldu"]:
        adim = slider_hiz.val * 0.85

        if durum["safha"] == "Isıtma":
            durum["t"] += adim
            T_yeni = min(hedef_T, T_onceki + 18.0 * adim)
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
        else:
            durum["t"] += adim
            T_yeni = max(25.0, T_onceki - (T_onceki - 25.0) * ortam["hiz"] * adim * 1.4 - 2.5 * adim)
            if T_yeni <= 26.0:
                gorev_kontrol()
                if durum["oyun_aktif"] and durum["gorev_tamamlandi"]:
                    durum["gorev_idx"] = (durum["gorev_idx"] + 1) % len(GOREVLER)
                sifirla()
                return

        durum["t_liste"].append(durum["t"])
        durum["T_liste"].append(T_yeni)

    T_simdi = durum["T_liste"][-1]

    # Sadece safha değiştiğinde konum ve buton rengini güncelle (sıfır kasma)
    if durum["safha"] != durum["son_safha"]:
        durum["son_safha"] = durum["safha"]
        if durum["safha"] == "Onay Bekleniyor":
            btn_onay.ax.set_facecolor("#d97706")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
        elif durum["safha"] == "Bekleme":
            btn_onay.ax.set_facecolor("#059669")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
        elif durum["safha"] == "Soğutma":
            btn_onay.ax.set_facecolor("#334155")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 2.5]))
        else:
            btn_onay.ax.set_facecolor("#334155")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))

    kutuk_poly.set_facecolor(sicaklik_rengi(T_simdi))
    isi_alpha = float(np.clip((T_simdi - 25.0) / 850.0, 0.2, 1.0))
    rezistans_sol.set_alpha(isi_alpha)
    rezistans_sag.set_alpha(isi_alpha)

    if durum["safha"] == "Onay Bekleniyor":
        txt_durum_kutu.set_text(f"{T_simdi:.0f} °C — 'Soğutmaya Geç (Onayla)' butonuna bas!")
    else:
        txt_durum_kutu.set_text(f"Parça Sıcaklığı: {T_simdi:.0f} °C  |  Safha: {durum['safha']}")

    cizgi_graf.set_data(durum["t_liste"], durum["T_liste"])
    nokta_graf.set_data([durum["t_liste"][-1]], [T_simdi])

    if durum["t"] + 10 > durum["graf_max_x"]:
        durum["graf_max_x"] = durum["t"] + 40
        ax_graf.set_xlim(0, durum["graf_max_x"])


rad_celik.on_clicked(sifirla)
rad_islem.on_clicked(sifirla)
rad_ortam.on_clicked(sifirla)
btn_onay.on_clicked(sogutmaya_gec)
btn_durdur.on_clicked(durdur_degistir)
btn_sifirla.on_clicked(sifirla)
btn_oyun.on_clicked(oyun_degistir)

sifirla()
ani = FuncAnimation(fig, guncelle, interval=85, blit=False, cache_frame_data=False)
plt.show()