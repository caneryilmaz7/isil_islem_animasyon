import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from matplotlib.widgets import Button, RadioButtons, Slider

# Ders notlarından (Isıl İşlem Hataları & Boş 11) derlenen işlemler ve kıyaslama matrisi
ISLEMLER = {
    "Su Verme": {
        "kisa_aciklama": "850-1100°C | Sertleştirme (Martenzit)",
        "tam_ad": "Su Verme Sertleştirmesi (Quenching)",
        "hedef_temp": 900,
        "bekleme_sure": 24.0,
        "ideal_ortamlar": ["Tuzlu Su", "Musluk Suyu", "Yağ"],
        "riskli_ortamlar": ["Yağ-Su Karışımı", "Sıvı Tuz"],
        "neden_ideal": "Martenzit oluşumu için kritik soğuma hızının üstüne çıkılmalı; karbon difüzyonla ayrılmaya vakit bulamamalıdır.",
        "yanlis_yaparsak": "Hava veya Fırın gibi yavaş ortamda soğutursan martenzit oluşmaz, yapı perlit/ferrit kalır ve istenen yüksek sertlik elde edilemez.",
    },
    "Normalizasyon": {
        "kisa_aciklama": "Ac3/Acm+45°C | Tane küçültme",
        "tam_ad": "Normalizasyon (Normalize Tavı)",
        "hedef_temp": 870,
        "bekleme_sure": 24.0,
        "ideal_ortamlar": ["Hava"],
        "riskli_ortamlar": ["Yağ", "Fırın (Çok Yavaş)"],
        "neden_ideal": "Fırın dışında sakin havada soğutma, ince perlit ve homojen tane yapısı verir; ötektoid üstünde karbür ağını parçalar.",
        "yanlis_yaparsak": "Suda soğutursan parça martenzit olup gevrer ve çatlar; fırında soğutursan taneler kaba kalır, dayanım düşer.",
    },
    "Menevişleme": {
        "kisa_aciklama": "150-450°C | Gevrekliği al, tokluk artır",
        "tam_ad": "Menevişleme (Tempering)",
        "hedef_temp": 420,
        "bekleme_sure": 26.0,
        "ideal_ortamlar": ["Hava", "Yağ"],
        "riskli_ortamlar": ["Musluk Suyu", "Fırın (Çok Yavaş)"],
        "neden_ideal": "Ac1 altında (150-450 °C) yapı dönüşümü olmaz; amaç kalıntı gerilmeyi gidermek ve tokluğu artırmaktır.",
        "yanlis_yaparsak": "Bazı çeliklerde yavaş soğutma 'meneviş kırılganlığına' (darbe dayanımı düşüşüne) yol açabilir; gereğinden yüksek sıcaklık sertliği aşırı düşürür.",
    },
    "Yumuşatma Tavı": {
        "kisa_aciklama": "Ac3/Ac1 üstü | Talaşlı işleme hazırlık",
        "tam_ad": "Tavlama / Yumuşatma Tavı",
        "hedef_temp": 850,
        "bekleme_sure": 32.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)"],
        "riskli_ortamlar": ["Hava"],
        "neden_ideal": "Fırın içinde çok yavaş soğutma, karbonun difüzyonuna tam izin vererek sertliği düşürür ve talaşlı işlemeyi kolaylaştırır.",
        "yanlis_yaparsak": "Su veya yağda soğutursan yumuşama yerine sertleşme (martenzit) ve çatlama/çarpılma oluşur; kesici takım kırılır.",
    },
    "Küreselleştirme": {
        "kisa_aciklama": "~700°C (Ac1) | Küresel karbür, süneklik",
        "tam_ad": "Küreselleştirme Tavı",
        "hedef_temp": 700,
        "bekleme_sure": 34.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)"],
        "riskli_ortamlar": ["Hava"],
        "neden_ideal": "Ac1 civarında uzun/salınımlı tavlama ve yavaş soğutma karbürleri küresel şekle sokarak maksimum süneklik sağlar.",
        "yanlis_yaparsak": "Hızlı soğutursan küresel karbür yapısı bozulur, iç gerilme artar ve yüksek karbonlu çeliğin işlenebilirliği kaybolur.",
    },
    "Gerilim Giderme": {
        "kisa_aciklama": "540-650°C | İç gerilmeleri düşür",
        "tam_ad": "Gerilim Giderme / Ara Tavı",
        "hedef_temp": 600,
        "bekleme_sure": 22.0,
        "ideal_ortamlar": ["Fırın (Çok Yavaş)", "Hava"],
        "riskli_ortamlar": ["Yağ"],
        "neden_ideal": "Faz dönüşümü olmadan (540-650 °C) döküm, kaynak ve soğuk şekil verme gerilmelerini güvenli şekilde azaltır.",
        "yanlis_yaparsak": "Suda veya tuzlu suda ani soğutursan var olan gerilmeyi gidermek yerine yeni ısıl şok ve çarpılma (DIN 17014) üretirsin.",
    },
    "Martemperleme": {
        "kisa_aciklama": "Ms üstü banyo + su | Çatlamasız sertlik",
        "tam_ad": "Martemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 26.0,
        "ideal_ortamlar": ["Sıvı Tuz", "Yağ-Su Karışımı"],
        "riskli_ortamlar": ["Yağ", "Musluk Suyu"],
        "neden_ideal": "Ms üstündeki tuz/kurşun banyosu kesit sıcaklığını eşitler; büzülme ile martenzit genleşmesini ayırıp çatlamayı önler.",
        "yanlis_yaparsak": "Doğrudan tuzlu suya atarsan ince ve kalın kesitler farklı hızda soğur, parça çarpılır veya çatlar.",
    },
    "Ostemperleme": {
        "kisa_aciklama": "Ms üstü banyo -> hava | Tok yapı",
        "tam_ad": "Ostemperleme",
        "hedef_temp": 860,
        "bekleme_sure": 28.0,
        "ideal_ortamlar": ["Sıvı Tuz"],
        "riskli_ortamlar": ["Hava", "Yağ"],
        "neden_ideal": "Ms üstü banyoda izotermal dönüşüm tamamlanıp havada soğutularak çatlama olmadan dengeli sertlik-tokluk alınır.",
        "yanlis_yaparsak": "Suda soğutursan izotermal dönüşüm gerçekleşmeden gevrek martenzit oluşur; tuz banyosu sonrası temizlik ihmal edilirse korozyon olur.",
    },
    "Sementasyon": {
        "kisa_aciklama": "850-950°C CO | Yüzeye karbon emdir",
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
    "Tuzlu Su": {
        "kisa_aciklama": "En hızlı | Çatlama riski yüksek",
        "hiz": 0.11,
        "temel_sure": 14,
        "sinif": "Çok Hızlı",
        "renk": "#38bdf8",
    },
    "Musluk Suyu": {
        "kisa_aciklama": "Çok hızlı | Karbonlu çelik",
        "hiz": 0.085,
        "temel_sure": 20,
        "sinif": "Hızlı",
        "renk": "#0ea5e9",
    },
    "Yağ-Su Karışımı": {
        "kisa_aciklama": "Orta-hızlı | Kademeli geçiş",
        "hiz": 0.062,
        "temel_sure": 28,
        "sinif": "Orta-Hızlı",
        "renk": "#2dd4bf",
    },
    "Yağ": {
        "kisa_aciklama": "Dengeli | Az çarpılma",
        "hiz": 0.045,
        "temel_sure": 38,
        "sinif": "Orta (Dengeli)",
        "renk": "#f59e0b",
    },
    "Sıvı Tuz": {
        "kisa_aciklama": "İzotermal banyo | Korozyon uyarısı",
        "hiz": 0.038,
        "temel_sure": 45,
        "sinif": "Banyo / Kademeli",
        "renk": "#e879f9",
    },
    "Hava": {
        "kisa_aciklama": "Orta-yavaş | Normalizasyon / Meneviş",
        "hiz": 0.022,
        "temel_sure": 72,
        "sinif": "Yavaş",
        "renk": "#94a3b8",
    },
    "Fırın (Çok Yavaş)": {
        "kisa_aciklama": "En yavaş | Yumuşatma / Küreselleştirme",
        "hiz": 0.010,
        "temel_sure": 135,
        "sinif": "Çok Yavaş",
        "renk": "#fb923c",
    },
}

CELIKLER = {
    "Ötektoid Altı (%C < 0.8)": {
        "kisa_aciklama": "Ac3 + 40-60°C östenitleme",
        "detay": "Ac3 + 40-60 °C üstünde östenitlenir; Ac3 altında yumuşak bölge bırakır.",
    },
    "Ötektoid Üstü (%C > 0.8)": {
        "kisa_aciklama": "Ac1-Acm arası; karbür ağına dikkat",
        "detay": "Ac1 - Acm arasında değerlendirilir; karbür/sementit ağına dikkat.",
    },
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
    oran = float(np.clip((T - 25.0) / 925.0, 0.0, 1.0))
    r = 0.45 + 0.55 * min(1.0, oran * 1.4)
    g = 0.48 * (1.0 - oran) + 0.65 * (oran ** 1.8)
    b = 0.52 * (1.0 - oran) + 0.10 * (oran ** 2.5)
    return (r, g, b)


celik_keys = list(CELIKLER.keys())
celik_labels = [f"{k}\n   ({v['kisa_aciklama']})" for k, v in CELIKLER.items()]
celik_map = dict(zip(celik_labels, celik_keys))

islem_keys = list(ISLEMLER.keys())
islem_labels = [f"{k}\n   ({v['kisa_aciklama']})" for k, v in ISLEMLER.items()]
islem_map = dict(zip(islem_labels, islem_keys))

ortam_keys = list(ORTAMLAR.keys())
ortam_labels = [f"{k}\n   ({v['kisa_aciklama']})" for k, v in ORTAMLAR.items()]
ortam_map = dict(zip(ortam_labels, ortam_keys))

plt.rcParams["figure.facecolor"] = "#0f172a"
plt.rcParams["axes.facecolor"] = "#1e293b"
plt.rcParams["text.color"] = "#f1f5f9"
plt.rcParams["axes.labelcolor"] = "#cbd5e1"
plt.rcParams["xtick.color"] = "#94a3b8"
plt.rcParams["ytick.color"] = "#94a3b8"
plt.rcParams["path.simplify"] = True
plt.rcParams["path.simplify_threshold"] = 0.5

fig = plt.figure(figsize=(17.0, 9.4))
fig.canvas.manager.set_window_title("Isıl İşlem Karar, Detaylı Süre Raporu ve Kıyaslama Simülatörü")

# Sol: Başlıklı ve Açıklamalı Seçim Panelleri
fig.text(0.014, 0.95, "1. ÇELİK SINIFI", fontsize=8.8, fontweight="bold", color="#38bdf8")
ax_rad_celik = fig.add_axes([0.012, 0.805, 0.21, 0.14])

fig.text(0.014, 0.775, "2. ISIL İŞLEM TÜRÜ", fontsize=8.8, fontweight="bold", color="#fb923c")
ax_rad_islem = fig.add_axes([0.012, 0.365, 0.21, 0.405])

fig.text(0.014, 0.335, "3. SOĞUTMA ORTAMI", fontsize=8.8, fontweight="bold", color="#4ade80")
ax_rad_ortam = fig.add_axes([0.012, 0.03, 0.21, 0.30])

rad_celik = RadioButtons(ax_rad_celik, celik_labels)
rad_islem = RadioButtons(ax_rad_islem, islem_labels)
rad_ortam = RadioButtons(ax_rad_ortam, ortam_labels)

for rb, fsize in ((rad_celik, 7.5), (rad_islem, 6.6), (rad_ortam, 6.8)):
    for lbl in rb.labels:
        lbl.set_fontsize(fsize)
        lbl.set_color("#f8fafc")

# Orta Üst: Fırın ve Soğutma Haznesi
ax_sim = fig.add_axes([0.24, 0.50, 0.35, 0.43])
ax_sim.set_xlim(0, 10)
ax_sim.set_ylim(0, 10)
ax_sim.set_xticks([])
ax_sim.set_yticks([])
ax_sim.set_title("Isıtma (Fırın) -> Bekletme -> Soğutma Hücresi", fontsize=10.2, fontweight="bold")

firin_dis = FancyBboxPatch(
    (1.2, 5.4), 7.6, 3.8, boxstyle="round,pad=0.12",
    facecolor="#291d18", edgecolor="#f97316", linewidth=2.2
)
ax_sim.add_patch(firin_dis)
ax_sim.text(1.5, 8.85, "ISITMA FIRINI (Bekletme: Sıcaklık her yere dağılsın)", fontsize=8.0, fontweight="bold", color="#fdba74")
rezistans_sol = ax_sim.plot([1.6, 1.6], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8, animated=True)[0]
rezistans_sag = ax_sim.plot([8.4, 8.4], [5.8, 8.5], color="#ef4444", linewidth=3, alpha=0.8, animated=True)[0]

banyo_kutu = Rectangle((1.2, 0.9), 7.6, 3.2, facecolor="#38bdf8", edgecolor="#94a3b8", linewidth=2, alpha=0.32)
ax_sim.add_patch(banyo_kutu)
txt_banyo_etiket = ax_sim.text(1.5, 3.75, "SOĞUTMA ORTAMI", fontsize=8.5, fontweight="bold", color="#e2e8f0")

kutuk_poly = Polygon(
    HAM_KUTUK_BASE + np.array([5.0, 7.1]),
    closed=True, facecolor="#64748b", edgecolor="#f8fafc", linewidth=1.6, animated=True
)
ax_sim.add_patch(kutuk_poly)
txt_durum_kutu = ax_sim.text(5.0, 0.3, "", fontsize=8.6, ha="center", fontweight="bold", color="#fef08a", animated=True)

# Sağ Üst: Zaman-Sıcaklık Grafiği
ax_graf = fig.add_axes([0.62, 0.50, 0.36, 0.43])
cizgi_graf, = ax_graf.plot([], [], color="#f97316", linewidth=2.5, animated=True)
nokta_graf, = ax_graf.plot([], [], "o", color="#fef08a", markersize=8, markeredgecolor="#ea580c", animated=True)
ax_graf.set_title("Zaman - Sıcaklık Çevrim Eğrisi (T-t)", fontsize=10.2, fontweight="bold")
ax_graf.set_xlabel("Zaman (t)", labelpad=2)
ax_graf.set_ylabel("Sıcaklık (°C)")
ax_graf.set_xlim(0, 140)
ax_graf.set_ylim(0, 1050)
ax_graf.tick_params(axis="both", labelsize=8)
ax_graf.grid(True, linestyle=":", alpha=0.35)

# Kontrol Satırı 1: Başlat / Durdur / İptal / Soğutmaya Geç / Görev Modu
ax_btn_baslat = fig.add_axes([0.24, 0.415, 0.072, 0.042])
ax_btn_durdur = fig.add_axes([0.318, 0.415, 0.075, 0.042])
ax_btn_iptal = fig.add_axes([0.399, 0.415, 0.072, 0.042])
ax_btn_onay = fig.add_axes([0.477, 0.415, 0.145, 0.042])
ax_btn_oyun = fig.add_axes([0.635, 0.415, 0.125, 0.042])

btn_baslat = Button(ax_btn_baslat, "Başlat", color="#16a34a", hovercolor="#15803d")
btn_durdur = Button(ax_btn_durdur, "Durdur", color="#ca8a04", hovercolor="#a16207")
btn_iptal = Button(ax_btn_iptal, "İptal", color="#dc2626", hovercolor="#b91c1c")
btn_onay = Button(ax_btn_onay, "Soğutmaya Geç", color="#059669", hovercolor="#047857")
btn_oyun = Button(ax_btn_oyun, "Görev Modu: Aç", color="#0284c7", hovercolor="#0369a1")

for b in (btn_baslat, btn_durdur, btn_iptal, btn_onay, btn_oyun):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(7.6)

# Kontrol Satırı 2: Akış Hızı ve Soğuma Süresi Kaydırıcıları (ayrı ve ferah)
ax_slider_hiz = fig.add_axes([0.295, 0.372, 0.28, 0.02])
ax_slider_soguma = fig.add_axes([0.695, 0.372, 0.275, 0.02])

slider_hiz = Slider(ax_slider_hiz, "Akış Hızı", 0.2, 2.5, valinit=0.8, valstep=0.1)
slider_soguma = Slider(ax_slider_soguma, "Soğuma Süresi", 0.4, 2.5, valinit=1.0, valstep=0.1)
slider_hiz.label.set_fontsize(8.0)
slider_soguma.label.set_fontsize(8.0)
slider_hiz.valtext.set_fontsize(8.0)
slider_soguma.valtext.set_fontsize(8.0)

# Detaylı Soğuma Süresi Raporu Paneli
txt_soguma_rapor = fig.text(
    0.24, 0.255, "", fontsize=8.0, fontweight="bold", color="#7dd3fc",
    bbox=dict(boxstyle="round,pad=0.42", facecolor="#0f172a", edgecolor="#38bdf8")
)

# Mühendislik Karar Paneli
txt_karar = fig.text(
    0.24, 0.198, "", fontsize=8.7, fontweight="bold", color="#4ade80",
    bbox=dict(boxstyle="round,pad=0.36", facecolor="#064e3b", edgecolor="#10b981")
)

# Alt Açıklama Paneli
txt_bilgi = fig.text(
    0.24, 0.025, "", fontsize=8.0, color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.45", facecolor="#1e293b", edgecolor="#334155")
)

HAREKETLILER = [kutuk_poly, rezistans_sol, rezistans_sag, txt_durum_kutu, cizgi_graf, nokta_graf]

durum = {
    "aktif": True,
    "iptal_edildi": False,
    "sogutma_onaylandi": False,
    "oyun_aktif": False,
    "gorev_idx": 0,
    "puan": 0,
    "gorev_tamamlandi": False,
    "t": 0.0,
    "bekleme_sayac": 0.0,
    "soguma_baslangic_t": None,
    "son_soguma_suresi": None,
    "son_hedef_sure": None,
    "t_liste": [0.0],
    "T_liste": [25.0],
    "safha": "Isıtma",
    "graf_max_x": 140.0,
    "son_safha": "",
    "son_durum_metni": "",
    "son_renk": None,
    "son_alpha": None,
}


def aktif_secimler():
    return (
        celik_map[rad_celik.value_selected],
        islem_map[rad_islem.value_selected],
        ortam_map[rad_ortam.value_selected],
    )


def soguma_raporu_guncelle():
    _, _, ortam_sec = aktif_secimler()
    ortam = ORTAMLAR[ortam_sec]
    katsayi = float(slider_soguma.val)
    hedef_sure = round(ortam["temel_sure"] * katsayi, 1)

    tuz_sure = round(ORTAMLAR["Tuzlu Su"]["temel_sure"] * katsayi, 1)
    yag_sure = round(ORTAMLAR["Yağ"]["temel_sure"] * katsayi, 1)
    hava_sure = round(ORTAMLAR["Hava"]["temel_sure"] * katsayi, 1)
    firin_sure = round(ORTAMLAR["Fırın (Çok Yavaş)"]["temel_sure"] * katsayi, 1)

    fark_tuz = round(hedef_sure - tuz_sure, 1)
    fark_firin = round(firin_sure - hedef_sure, 1)

    if durum["safha"] == "Soğutma" and durum["soguma_baslangic_t"] is not None:
        gecen_soguma = round(durum["t"] - durum["soguma_baslangic_t"], 1)
        anlik_durum = f"Anlık Soğuma: {gecen_soguma:.1f} / ~{hedef_sure:.1f} br"
    elif durum["son_soguma_suresi"] is not None and durum["son_hedef_sure"] is not None:
        sapma = round(durum["son_soguma_suresi"] - durum["son_hedef_sure"], 1)
        anlik_durum = f"Son Soğuma: {durum['son_soguma_suresi']:.1f} br (Hedef: {durum['son_hedef_sure']:.1f} br, Fark: {sapma:+.1f} br)"
    else:
        anlik_durum = "Soğuma safhası bekleniyor"

    txt_soguma_rapor.set_text(
        f"DETAYLI SOĞUMA SÜRESİ RAPORU — Ortam: {ortam_sec} ({ortam['sinif']}) | Süre Çarpanı: {katsayi:.1f}x\n"
        f"• Seçili Ortam Tahmini Süresi: ~{hedef_sure:.1f} br | Tuzlu Suya Göre Fark: +{fark_tuz:.1f} br | Fırına Göre Fark: -{fark_firin:.1f} br\n"
        f"• Ortamlar Arası Süre Kıyaslaması ({katsayi:.1f}x): Tuzlu Su ~{tuz_sure:.1f} br | Yağ ~{yag_sure:.1f} br | Hava ~{hava_sure:.1f} br | Fırın ~{firin_sure:.1f} br\n"
        f"• Çevrim Süre Takibi: {anlik_durum}"
    )


def bilgi_panelini_guncelle():
    celik_sec, islem_sec, ortam_sec = aktif_secimler()
    islem = ISLEMLER[islem_sec]
    ortam = ORTAMLAR[ortam_sec]

    banyo_kutu.set_facecolor(ortam["renk"])
    txt_banyo_etiket.set_text(f"SOĞUTMA ORTAMI: {ortam_sec}")

    if ortam_sec in islem["ideal_ortamlar"]:
        karar_baslik = f"DOĞRU MÜHENDİSLİK SEÇİMİ: {islem_sec} + {ortam_sec} (İdeal Kombinasyon)"
        txt_karar.set_color("#86efac")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.36", facecolor="#064e3b", edgecolor="#10b981"))
    elif ortam_sec in islem["riskli_ortamlar"]:
        karar_baslik = f"RİSKLİ / SINIRDA SEÇİM: {islem_sec} + {ortam_sec} (İdeal: {', '.join(islem['ideal_ortamlar'])})"
        txt_karar.set_color("#fde047")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.36", facecolor="#451a03", edgecolor="#f59e0b"))
    else:
        karar_baslik = f"HATALI SEÇİM: {islem_sec} için {ortam_sec} uygun değil! (İdeal: {', '.join(islem['ideal_ortamlar'])})"
        txt_karar.set_color("#fca5a5")
        txt_karar.set_bbox(dict(boxstyle="round,pad=0.36", facecolor="#450a0a", edgecolor="#ef4444"))

    txt_karar.set_text(karar_baslik)

    gorev_satiri = ""
    if durum["oyun_aktif"]:
        g = GOREVLER[durum["gorev_idx"]]
        sonuc = "TAMAMLANDI (+Puan)" if durum["gorev_tamamlandi"] else "Doğru işlem + ortam bekleniyor..."
        gorev_satiri = f"\n[OYUN | Puan: {durum['puan']}] {g['baslik']} -> {sonuc}"

    txt_bilgi.set_text(
        f"Safhalar: 1) Isıtma -> 2) Bekletme (Sıcaklık her yere dağılsın ve homojenlik sağlansın!) -> 3) Soğutma\n"
        f"Çelik ({celik_sec}): {CELIKLER[celik_sec]['detay']}\n"
        f"Neden İdeal Ortam ({', '.join(islem['ideal_ortamlar'])})? {islem['neden_ideal']}\n"
        f"Yanlış Ortamla Yaparsak Ne Olur? {islem['yanlis_yaparsak']}{gorev_satiri}"
    )
    soguma_raporu_guncelle()


def cevrimi_temizle():
    durum["t"] = 0.0
    durum["bekleme_sayac"] = 0.0
    durum["sogutma_onaylandi"] = False
    durum["gorev_tamamlandi"] = False
    durum["soguma_baslangic_t"] = None
    durum["t_liste"] = [0.0]
    durum["T_liste"] = [25.0]
    durum["safha"] = "Isıtma"
    durum["son_safha"] = ""
    durum["son_durum_metni"] = ""
    durum["son_renk"] = None
    durum["son_alpha"] = None
    durum["graf_max_x"] = 140.0
    kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
    kutuk_poly.set_facecolor(sicaklik_rengi(25.0))
    cizgi_graf.set_data([], [])
    nokta_graf.set_data([], [])
    ax_graf.set_xlim(0, 140)


def sifirla(_=None):
    cevrimi_temizle()
    durum["aktif"] = True
    durum["iptal_edildi"] = False
    bilgi_panelini_guncelle()
    fig.canvas.draw_idle()


def baslat_action(_=None):
    if durum["iptal_edildi"]:
        cevrimi_temizle()
        durum["iptal_edildi"] = False
    durum["aktif"] = True
    bilgi_panelini_guncelle()
    fig.canvas.draw_idle()


def durdur_action(_=None):
    durum["aktif"] = False
    txt_durum_kutu.set_text(f"Parça: {durum['T_liste'][-1]:.0f} °C  |  DURDURULDU")
    durum["son_durum_metni"] = txt_durum_kutu.get_text()
    fig.canvas.draw_idle()


def iptal_action(_=None):
    cevrimi_temizle()
    durum["aktif"] = False
    durum["iptal_edildi"] = True
    txt_durum_kutu.set_text("İPTAL EDİLDİ — Yeniden başlamak için 'Başlat'a bas.")
    durum["son_durum_metni"] = txt_durum_kutu.get_text()
    bilgi_panelini_guncelle()
    fig.canvas.draw_idle()


def sogutmaya_gec(_=None):
    if durum["safha"] in ("Bekleme (Sıcaklık Dağılıyor)", "Onay Bekleniyor"):
        _, _, ortam_sec = aktif_secimler()
        durum["sogutma_onaylandi"] = True
        durum["safha"] = "Soğutma"
        durum["aktif"] = True
        durum["iptal_edildi"] = False
        durum["soguma_baslangic_t"] = durum["t"]
        durum["son_hedef_sure"] = round(ORTAMLAR[ortam_sec]["temel_sure"] * float(slider_soguma.val), 1)
        soguma_raporu_guncelle()
        fig.canvas.draw_idle()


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
    if not durum["aktif"] or durum["iptal_edildi"]:
        return HAREKETLILER

    _, islem_sec, ortam_sec = aktif_secimler()
    islem = ISLEMLER[islem_sec]
    ortam = ORTAMLAR[ortam_sec]
    hedef_T = islem["hedef_temp"]
    T_onceki = durum["T_liste"][-1]
    adim = float(slider_hiz.val) * 1.1

    if durum["safha"] == "Isıtma":
        durum["t"] += adim
        T_yeni = min(hedef_T, T_onceki + 22.0 * adim)
        if T_yeni >= hedef_T - 0.5:
            durum["safha"] = "Bekleme (Sıcaklık Dağılıyor)"
            durum["bekleme_sayac"] = 0.0
    elif durum["safha"] == "Bekleme (Sıcaklık Dağılıyor)":
        durum["t"] += adim
        durum["bekleme_sayac"] += adim
        T_yeni = hedef_T
        if durum["sogutma_onaylandi"]:
            durum["safha"] = "Soğutma"
            durum["soguma_baslangic_t"] = durum["t"]
            durum["son_hedef_sure"] = round(ortam["temel_sure"] * float(slider_soguma.val), 1)
        elif durum["bekleme_sayac"] >= islem["bekleme_sure"]:
            durum["safha"] = "Onay Bekleniyor"
    elif durum["safha"] == "Onay Bekleniyor":
        T_yeni = hedef_T
        if durum["sogutma_onaylandi"]:
            durum["safha"] = "Soğutma"
            durum["soguma_baslangic_t"] = durum["t"]
            durum["son_hedef_sure"] = round(ortam["temel_sure"] * float(slider_soguma.val), 1)
    else:
        soguma_olcek = 1.0 / float(slider_soguma.val)
        durum["t"] += adim
        T_yeni = max(
            25.0,
            T_onceki - ((T_onceki - 25.0) * ortam["hiz"] * 1.4 + 2.5) * adim * soguma_olcek,
        )
        if T_yeni <= 26.0:
            if durum["soguma_baslangic_t"] is not None:
                durum["son_soguma_suresi"] = round(durum["t"] - durum["soguma_baslangic_t"], 1)
            gorev_kontrol()
            if durum["oyun_aktif"] and durum["gorev_tamamlandi"]:
                durum["gorev_idx"] = (durum["gorev_idx"] + 1) % len(GOREVLER)
            cevrimi_temizle()
            bilgi_panelini_guncelle()
            fig.canvas.draw_idle()
            return HAREKETLILER

    durum["t_liste"].append(durum["t"])
    durum["T_liste"].append(T_yeni)
    T_simdi = T_yeni

    safha_degisti = False
    if durum["safha"] != durum["son_safha"]:
        durum["son_safha"] = durum["safha"]
        safha_degisti = True
        if durum["safha"] == "Onay Bekleniyor":
            btn_onay.ax.set_facecolor("#d97706")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
        elif durum["safha"] == "Bekleme (Sıcaklık Dağılıyor)":
            btn_onay.ax.set_facecolor("#059669")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
        elif durum["safha"] == "Soğutma":
            btn_onay.ax.set_facecolor("#334155")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 2.5]))
        else:
            btn_onay.ax.set_facecolor("#334155")
            kutuk_poly.set_xy(HAM_KUTUK_BASE + np.array([5.0, 7.1]))
        soguma_raporu_guncelle()
    elif durum["safha"] == "Soğutma":
        soguma_raporu_guncelle()

    renk = sicaklik_rengi(T_simdi)
    if renk != durum["son_renk"]:
        kutuk_poly.set_facecolor(renk)
        durum["son_renk"] = renk

    isi_alpha = round(float(np.clip((T_simdi - 25.0) / 850.0, 0.2, 1.0)), 2)
    if isi_alpha != durum["son_alpha"]:
        rezistans_sol.set_alpha(isi_alpha)
        rezistans_sag.set_alpha(isi_alpha)
        durum["son_alpha"] = isi_alpha

    if durum["safha"] == "Bekleme (Sıcaklık Dağılıyor)":
        yeni_metin = f"{T_simdi:.0f} °C — Bekletme: Sıcaklık her yere dağılıyor"
    elif durum["safha"] == "Onay Bekleniyor":
        yeni_metin = f"{T_simdi:.0f} °C — Sıcaklık dağıldı! 'Soğutmaya Geç'e bas."
    else:
        yeni_metin = f"Parça: {T_simdi:.0f} °C  |  Safha: {durum['safha']}"

    if yeni_metin != durum["son_durum_metni"]:
        txt_durum_kutu.set_text(yeni_metin)
        durum["son_durum_metni"] = yeni_metin

    cizgi_graf.set_data(durum["t_liste"], durum["T_liste"])
    nokta_graf.set_data([durum["t_liste"][-1]], [T_simdi])

    if durum["t"] + 10 > durum["graf_max_x"]:
        durum["graf_max_x"] = durum["t"] + 50
        ax_graf.set_xlim(0, durum["graf_max_x"])
        fig.canvas.draw_idle()
    elif safha_degisti or durum["safha"] == "Soğutma":
        fig.canvas.draw_idle()

    return HAREKETLILER


rad_celik.on_clicked(sifirla)
rad_islem.on_clicked(sifirla)
rad_ortam.on_clicked(sifirla)
slider_soguma.on_changed(lambda val: (soguma_raporu_guncelle(), fig.canvas.draw_idle()))
btn_baslat.on_clicked(baslat_action)
btn_durdur.on_clicked(durdur_action)
btn_iptal.on_clicked(iptal_action)
btn_onay.on_clicked(sogutmaya_gec)
btn_oyun.on_clicked(oyun_degistir)

sifirla()
ani = FuncAnimation(fig, guncelle, interval=60, blit=True, cache_frame_data=False)
plt.show()