import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, RadioButtons, Slider

# Ders notlarından (Isıl İşlem Hataları & Boş 11) derlenen ısıl işlemler
ISLEMLER = {
    "Su Verme": {
        "tam_ad": "Su Verme Sertleştirmesi",
        "hedef_temp": 900,
        "bekleme_katsayi": 1.0,
        "ortam_onerisi": ["Tuzlu Su", "Musluk Suyu", "Yağ", "Sıvı Tuz"],
        "faz": "Östenit -> Martenzit (sert, yüksek iç gerilme)",
        "uyari": "Aşırı soğuma çatlama/çarpılma yapar; tufal ısı akışını geciktirir. Hemen menevişle!",
    },
    "Normalizasyon": {
        "tam_ad": "Normalizasyon (Normalize Tavı)",
        "hedef_temp": 870,
        "bekleme_katsayi": 1.0,
        "ortam_onerisi": ["Hava"],
        "faz": "İnce taneli homojen yapı / karbür ağı dağılır",
        "uyari": "Yumuşatma tavına göre daha yüksek dayanım ve sertlik verir.",
    },
    "Menevişleme": {
        "tam_ad": "Menevişleme (Tempering)",
        "hedef_temp": 420,
        "bekleme_katsayi": 1.1,
        "ortam_onerisi": ["Hava", "Yağ"],
        "faz": "Martenzit gevrekliği ve iç gerilme azalır; tokluk artar",
        "uyari": "Su vermeden hemen sonra yapılmalıdır; meneviş kırılganlığına dikkat!",
    },
    "Yumuşatma Tavı": {
        "tam_ad": "Tavlama / Yumuşatma Tavı",
        "hedef_temp": 850,
        "bekleme_katsayi": 1.5,
        "ortam_onerisi": ["Fırın (Çok Yavaş)"],
        "faz": "Sertlik düşer, talaşlı işleme / soğuk şekillendirme kolaylaşır",
        "uyari": "Ötektoid üstü çeliklerde tane sınırındaki sementit ağı talaşlı işlemeyi zorlaştırabilir.",
    },
    "Küreselleştirme": {
        "tam_ad": "Küreselleştirme Tavı",
        "hedef_temp": 700,
        "bekleme_katsayi": 1.6,
        "ortam_onerisi": ["Fırın (Çok Yavaş)"],
        "faz": "Ferritik matris + küresel karbürler; süneklik artar",
        "uyari": "Gereğinden uzun bekletilirse sementit birleşip uzayabilir.",
    },
    "Gerilim Giderme": {
        "tam_ad": "Gerilim Giderme / Ara Tavı",
        "hedef_temp": 600,
        "bekleme_katsayi": 1.0,
        "ortam_onerisi": ["Fırın (Çok Yavaş)", "Hava"],
        "faz": "Kalıntı gerilmeler azalır (540-650 °C / ara tavı 550-680 °C)",
        "uyari": "Soğuk şekil verilmiş veya kesit farkı olan parçalar yavaş ısıtılmalıdır.",
    },
    "Martemperleme": {
        "tam_ad": "Martemperleme",
        "hedef_temp": 860,
        "bekleme_katsayi": 1.2,
        "ortam_onerisi": ["Sıvı Tuz", "Yağ-Su Karışımı"],
        "faz": "Ms üstü banyoda sıcaklık eşitlenir -> su verme ile martenzit",
        "uyari": "Büzülme ve martenzit genleşmesini ayırarak çatlama riskini azaltır.",
    },
    "Ostemperleme": {
        "tam_ad": "Ostemperleme",
        "hedef_temp": 860,
        "bekleme_katsayi": 1.3,
        "ortam_onerisi": ["Sıvı Tuz"],
        "faz": "Ms üstü banyoda izotermal dönüşüm -> havada soğutma",
        "uyari": "Tuz banyoları korozif olabilir; işlem sonrası temizliğe dikkat edilmelidir.",
    },
    "Sementasyon": {
        "tam_ad": "Sementasyon (Yüzey Sertleştirme)",
        "hedef_temp": 910,
        "bekleme_katsayi": 1.4,
        "ortam_onerisi": ["Yağ", "Tuzlu Su"],
        "faz": "CO ortamında (850-950 °C) yüzeye karbon difüzyonu",
        "uyari": "Atmosfer kontrolsüzse dekarbürizasyon veya aşırı karbürizasyon oluşur.",
    },
}

ORTAMLAR = {
    "Tuzlu Su": {"soguma_hizi": 0.095, "renk": "#38bdf8", "risk": "Yüksek şok: çatlama/çarpılma riski"},
    "Musluk Suyu": {"soguma_hizi": 0.075, "renk": "#0ea5e9", "risk": "Hızlı soğuma: iç gerilme oluşabilir"},
    "Yağ-Su Karışımı": {"soguma_hizi": 0.055, "renk": "#2dd4bf", "risk": "Orta-hızlı soğuma"},
    "Yağ": {"soguma_hizi": 0.042, "renk": "#f59e0b", "risk": "Dengeli soğuma, daha az çarpılma"},
    "Sıvı Tuz": {"soguma_hizi": 0.035, "renk": "#e879f9", "risk": "Banyo soğutması; korozif tuz kalıntısına dikkat"},
    "Hava": {"soguma_hizi": 0.020, "renk": "#94a3b8", "risk": "Sakin havada daha yavaş soğuma"},
    "Fırın (Çok Yavaş)": {"soguma_hizi": 0.009, "renk": "#fb923c", "risk": "Çok yavaş soğuma: yumuşama/küreselleşme"},
}

CELIKLER = {
    "Ötektoid Altı (%C < 0.8)": "Ac3 + 40-60 °C üstünde östenitlenir; Ac3 altı yumuşak bölge bırakır.",
    "Ötektoid Üstü (%C > 0.8)": "Ac1 - Acm arasında değerlendirilir; karbür/sementit ağına dikkat.",
}

GOREVLER = [
    {
        "baslik": "Görev 1: Yüksek Sertlik İçin Su Verme",
        "aciklama": "Çeliği östenitleyip çok hızlı soğutarak martenzit elde et (Tuzlu Su veya Musluk Suyu).",
        "islem": "Su Verme",
        "ortamlar": ["Tuzlu Su", "Musluk Suyu"],
        "puan": 100,
    },
    {
        "baslik": "Görev 2: Talaşlı İşleme İçin Yumuşatma",
        "aciklama": "Sertliği düşürüp işlenebilirliği artırmak için fırında çok yavaş soğutulan tavı seç.",
        "islem": "Yumuşatma Tavı",
        "ortamlar": ["Fırın (Çok Yavaş)"],
        "puan": 100,
    },
    {
        "baslik": "Görev 3: Karbürleri Küresel Hale Getir",
        "aciklama": "Ac1 civarında tavlayıp yavaş soğutarak sünekliği ve işlenebilirliği artır.",
        "islem": "Küreselleştirme",
        "ortamlar": ["Fırın (Çok Yavaş)"],
        "puan": 120,
    },
    {
        "baslik": "Görev 4: Gevrekliği Azalt ve Tokluk Kazandır",
        "aciklama": "Su verilmiş yapının kalıntı gerilmesini ve gevrekliğini azaltmak için menevişleme seç.",
        "islem": "Menevişleme",
        "ortamlar": ["Hava", "Yağ"],
        "puan": 100,
    },
    {
        "baslik": "Görev 5: Düşük Karbonlu Yüzeyi Sertleştir",
        "aciklama": "Yüzeye karbon emdirerek sert dış yüzey elde etmek için sementasyon seç.",
        "islem": "Sementasyon",
        "ortamlar": ["Yağ", "Tuzlu Su"],
        "puan": 120,
    },
]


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

fig = plt.figure(figsize=(15.5, 8.2))
fig.canvas.manager.set_window_title("3B Isıl İşlem Simülatörü ve Görev Oyunu (Python)")

# 3B Görünüm (Sol Üst) ve Zaman-Sıcaklık Grafiği (Sağ Üst)
ax_3d = fig.add_axes([0.24, 0.36, 0.34, 0.56], projection="3d")
ax_graf = fig.add_axes([0.62, 0.36, 0.35, 0.56])
ax_3d.set_facecolor("#1e293b")

# Seçim Panelleri (Sol)
ax_rad_celik = fig.add_axes([0.02, 0.72, 0.19, 0.18])
ax_rad_islem = fig.add_axes([0.02, 0.34, 0.19, 0.35])
ax_rad_ortam = fig.add_axes([0.02, 0.05, 0.19, 0.26])

rad_celik = RadioButtons(ax_rad_celik, list(CELIKLER.keys()))
rad_islem = RadioButtons(ax_rad_islem, list(ISLEMLER.keys()))
rad_ortam = RadioButtons(ax_rad_ortam, list(ORTAMLAR.keys()))

for rb in (rad_celik, rad_islem, rad_ortam):
    for lbl in rb.labels:
        lbl.set_fontsize(8)
        lbl.set_color("#f8fafc")

# Kontrol Butonları ve Hız Kaydırıcısı
ax_btn_durdur = fig.add_axes([0.24, 0.25, 0.10, 0.05])
ax_btn_sifirla = fig.add_axes([0.35, 0.25, 0.10, 0.05])
ax_btn_oyun = fig.add_axes([0.46, 0.25, 0.12, 0.05])
ax_slider_hiz = fig.add_axes([0.65, 0.265, 0.29, 0.03])

btn_durdur = Button(ax_btn_durdur, "Durdur", color="#334155", hovercolor="#475569")
btn_sifirla = Button(ax_btn_sifirla, "Sıfırla", color="#334155", hovercolor="#475569")
btn_oyun = Button(ax_btn_oyun, "Görev Modu: Aç", color="#0284c7", hovercolor="#0369a1")
slider_hiz = Slider(ax_slider_hiz, "Hız", 0.2, 2.5, valinit=0.7, valstep=0.1)

for b in (btn_durdur, btn_sifirla, btn_oyun):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8.5)

txt_durum = fig.text(
    0.24, 0.04, "", fontsize=8.8, color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.55", facecolor="#1e293b", edgecolor="#334155")
)

# 3B Silindir Örgüsü
theta = np.linspace(0, 2 * np.pi, 28)
z_sil = np.linspace(0, 2.2, 10)
TH, Z_S = np.meshgrid(theta, z_sil)
R_sil = 0.65
X_S = R_sil * np.cos(TH)
Y_S = R_sil * np.sin(TH)

# 3B Soğutma Tankı Yüzeyi
xt = np.linspace(-1.6, 1.6, 2)
yt = np.linspace(-1.6, 1.6, 2)
XT, YT = np.meshgrid(xt, yt)
ZT = np.ones_like(XT) * 1.1

durum = {
    "durduruldu": False,
    "oyun_aktif": False,
    "gorev_idx": 0,
    "puan": 0,
    "gorev_tamamlandi": False,
    "t": 0.0,
    "t_liste": [0.0],
    "T_liste": [25.0],
    "safha": "Isıtma",
}


def aktif_secimler():
    return rad_celik.value_selected, rad_islem.value_selected, rad_ortam.value_selected


def sifirla(_=None):
    durum["t"] = 0.0
    durum["t_liste"] = [0.0]
    durum["T_liste"] = [25.0]
    durum["safha"] = "Isıtma"
    durum["gorev_tamamlandi"] = False
    ax_graf.cla()
    ax_graf.set_title("Zaman - Sıcaklık Eğrisi (T-t)", fontsize=10.5, fontweight="bold")
    ax_graf.set_xlabel("Zaman (t)")
    ax_graf.set_ylabel("Sıcaklık (°C)")
    ax_graf.set_xlim(0, 120)
    ax_graf.set_ylim(0, 1050)
    ax_graf.grid(True, linestyle=":", alpha=0.35)


def gorev_kontrol():
    if not durum["oyun_aktif"] or durum["gorev_tamamlandi"]:
        return
    celik_sec, islem_sec, ortam_sec = aktif_secimler()
    gorev = GOREVLER[durum["gorev_idx"]]
    if islem_sec == gorev["islem"] and ortam_sec in gorev["ortamlar"] and durum["safha"] == "Soğutma":
        durum["puan"] += gorev["puan"]
        durum["gorev_tamamlandi"] = True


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


def guncelle(_):
    celik_sec, islem_sec, ortam_sec = aktif_secimler()
    islem_bilgi = ISLEMLER[islem_sec]
    ortam_bilgi = ORTAMLAR[ortam_sec]
    hedef_T = islem_bilgi["hedef_temp"]
    T_onceki = durum["T_liste"][-1]

    if not durum["durduruldu"]:
        hiz = slider_hiz.val * 0.65
        durum["t"] += hiz

        if durum["safha"] == "Isıtma":
            T_yeni = min(hedef_T, T_onceki + 18.0 * hiz)
            if T_yeni >= hedef_T - 0.5:
                durum["safha"] = "Bekleme"
        elif durum["safha"] == "Bekleme":
            T_yeni = hedef_T
            if durum["t"] >= (35.0 * islem_bilgi["bekleme_katsayi"]):
                durum["safha"] = "Soğutma"
        else:
            T_yeni = max(25.0, T_onceki - (T_onceki - 25.0) * ortam_bilgi["soguma_hizi"] * hiz * 1.4 - 3.0 * hiz)
            if T_yeni <= 26.0:
                T_yeni = 25.0
                gorev_kontrol()
                if durum["oyun_aktif"] and durum["gorev_tamamlandi"]:
                    durum["gorev_idx"] = (durum["gorev_idx"] + 1) % len(GOREVLER)
                durum["t"] = 0.0
                durum["t_liste"] = [0.0]
                durum["T_liste"] = [25.0]
                durum["safha"] = "Isıtma"
                durum["gorev_tamamlandi"] = False
                return

        durum["t_liste"].append(durum["t"])
        durum["T_liste"].append(T_yeni)

    T_simdi = durum["T_liste"][-1]
    z_ofset = 1.6 if durum["safha"] == "Soğutma" else 2.2

    ax_3d.cla()
    ax_3d.set_facecolor("#1e293b")
    ax_3d.set_xlim(-1.8, 1.8)
    ax_3d.set_ylim(-1.8, 1.8)
    ax_3d.set_zlim(0.5, 4.8)
    ax_3d.set_title(f"3B Numune: {T_simdi:.0f} °C ({durum['safha']})", fontsize=10, fontweight="bold")

    # Soğutma tankı
    ax_3d.plot_surface(XT, YT, ZT, color=ortam_bilgi["renk"], alpha=0.28)
    # Çelik silindir
    ax_3d.plot_surface(X_S, Y_S, Z_S + z_ofset, color=sicaklik_rengi(T_simdi), alpha=0.95)

    ax_graf.cla()
    ax_graf.set_title("Zaman - Sıcaklık Eğrisi (T-t)", fontsize=10.5, fontweight="bold")
    ax_graf.set_xlabel("Zaman (t)")
    ax_graf.set_ylabel("Sıcaklık (°C)")
    ax_graf.set_xlim(0, max(120, durum["t"] + 10))
    ax_graf.set_ylim(0, 1050)
    ax_graf.grid(True, linestyle=":", alpha=0.35)
    ax_graf.plot(durum["t_liste"], durum["T_liste"], color="#f97316", linewidth=2.5)
    ax_graf.scatter([durum["t_liste"][-1]], [T_simdi], color="#fef08a", s=45, zorder=5)

    gorev_metni = ""
    if durum["oyun_aktif"]:
        g = GOREVLER[durum["gorev_idx"]]
        durum_notu = "GÖREV TAMAMLANDI! Puan eklendi." if durum["gorev_tamamlandi"] else "Görev bekleniyor..."
        gorev_metni = f"\n[OYUN - Puan: {durum['puan']}] {g['baslik']}: {g['aciklama']} ({durum_notu})"

    txt_durum.set_text(
        f"Çelik: {celik_sec} -> {CELIKLER[celik_sec]}\n"
        f"İşlem: {islem_bilgi['tam_ad']} | Ortam: {ortam_sec} ({ortam_bilgi['risk']}) | Faz: {islem_bilgi['faz']}\n"
        f"Ders Notu Uyarısı: {islem_bilgi['uyari']}{gorev_metni}"
    )


rad_celik.on_clicked(sifirla)
rad_islem.on_clicked(sifirla)
rad_ortam.on_clicked(sifirla)
btn_durdur.on_clicked(durdur_degistir)
btn_sifirla.on_clicked(sifirla)
btn_oyun.on_clicked(oyun_degistir)

sifirla()
ani = FuncAnimation(fig, guncelle, interval=80, blit=False, cache_frame_data=False)
plt.show()