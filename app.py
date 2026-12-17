import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from matplotlib.widgets import Button

ISLEMLER = [
    {
        "kisa_ad": "Su Verme",
        "ad": "Su Verme Sertleştirmesi (Quenching)",
        "sicaklik": "Genellikle 850 - 1100 °C (Östenitlenme bölgesi)",
        "ortam": "Tuzlu su / Musluk suyu / Sıvı tuz / Yağ-su karışımı / Yağ / Hava",
        "ortam_renk": "#38bdf8",
        "faz": "Kritik soğuma hızı üstünde soğutma -> Martenzit (çok sert, hacimsel büyüme ve iç gerilme artar)",
        "hata_notu": "Aşırı soğuma hızı çatlama/çarpılma yapar; tufal ısı akışını geciktirir. Hemen menevişlenmelidir.",
        "t": [0, 20, 45, 50, 58, 90],
        "T": [25, 900, 900, 320, 80, 25],
    },
    {
        "kisa_ad": "Normalizasyon",
        "ad": "Normalizasyon (Normalize Tavı)",
        "sicaklik": "Kritik sıcaklığın (Ac3 / Acm) ~40-50 °C üzeri",
        "ortam": "Fırın dışında sakin hava",
        "ortam_renk": "#94a3b8",
        "faz": "İnce taneli homojen yapı / ince perlit; sementit/karbür ağı parçalanır",
        "hata_notu": "Yumuşatma tavına göre mukavemet ve sertliği artırır; kesit farkı olan parçalarda çarpılmaya dikkat.",
        "t": [0, 22, 47, 72, 105, 130],
        "T": [25, 870, 870, 520, 180, 25],
    },
    {
        "kisa_ad": "Menevişleme",
        "ad": "Menevişleme (Tempering)",
        "sicaklik": "Ac1 altında (150 - 450 °C; <205 °C yüksek sertlik, >425 °C yüksek tokluk)",
        "ortam": "Hava veya uygun soğuma hızı",
        "ortam_renk": "#a3e635",
        "faz": "Martenzit gevrekliği ve iç gerilme azalır; tokluk/süneklik artar (205 °C'de büyük ölçüde, 480 °C'de tamamen)",
        "hata_notu": "Su vermeden hemen sonra yapılmalıdır; belirli sıcaklıklarda veya yavaş soğumada meneviş kırılganlığı görülebilir.",
        "t": [0, 18, 48, 72, 100],
        "T": [25, 420, 420, 190, 25],
    },
    {
        "kisa_ad": "Yumuşatma Tavı",
        "ad": "Tavlama / Yumuşatma Tavı",
        "sicaklik": "Ötektoid altı: Ac3 üstü | Ötektoid üstü: Ac1 üstü",
        "ortam": "Fırın içinde çok yavaş soğutma",
        "ortam_renk": "#fb923c",
        "faz": "İç gerilme azalır, sertlik düşer; talaşlı işleme/soğuk şekillendirme kolaylaşır",
        "hata_notu": "Ötektoid üstü çeliklerde tane sınırındaki sementit ağı talaşlı işlemeyi zorlaştırabilir.",
        "t": [0, 25, 60, 115, 175, 220],
        "T": [25, 850, 850, 620, 320, 25],
    },
    {
        "kisa_ad": "Küreselleştirme",
        "ad": "Küreselleştirme Tavı",
        "sicaklik": "Ac1 civarı (~700 °C, uzun süreli veya salınımlı tavlama)",
        "ortam": "Fırın içinde yavaş soğutma",
        "ortam_renk": "#f59e0b",
        "faz": "Ferritik matris içinde küresel karbürler; süneklik ve işlenebilirlik artar",
        "hata_notu": "Gereğinden uzun tutulursa sementit parçacıkları birleşip uzayabilir ve işlenebilirliği düşürebilir.",
        "t": [0, 20, 75, 120, 170],
        "T": [25, 700, 700, 480, 25],
    },
    {
        "kisa_ad": "Gerilim Giderme",
        "ad": "Gerilim Giderme Tavı ve Ara Tavı",
        "sicaklik": "Gerilim giderme: ~540-650 °C | Ara tavı: ~550-680 °C (Ac1 altı)",
        "ortam": "Yavaş soğutma",
        "ortam_renk": "#cbd5e1",
        "faz": "Döküm, kaynak ve soğuk şekil verme kalıntı gerilmeleri azalır; soğuk şekillendirmeye hazırlık sağlar",
        "hata_notu": "Soğuk şekil verilmiş veya ince-kalın kesitli parçalar çarpılmayı önlemek için kontrollü/yavaş ısıtılmalıdır.",
        "t": [0, 18, 45, 75, 105],
        "T": [25, 600, 600, 320, 25],
    },
    {
        "kisa_ad": "Martemperleme",
        "ad": "Martemperleme",
        "sicaklik": "Östenitleme -> Ms hemen üstü banyo -> ardından su verme",
        "ortam": "Kurşun / Tuz banyosu + Su",
        "ortam_renk": "#f472b6",
        "faz": "Kesitte sıcaklık eşitlendikten sonra su verme ile martenzit elde edilir",
        "hata_notu": "Soğuma büzülmesi ile martenzit genleşmesini ayırarak büyük/farklı kesitli parçalarda su verme çatlağını önler.",
        "t": [0, 20, 40, 46, 70, 82, 100],
        "T": [25, 860, 860, 310, 310, 90, 25],
    },
    {
        "kisa_ad": "Ostemperleme",
        "ad": "Ostemperleme",
        "sicaklik": "Östenitleme -> Ms üstü banyoda dönüşüm tamamlanana kadar bekletme",
        "ortam": "Kurşun / Tuz banyosu -> Hava soğutma",
        "ortam_renk": "#c084fc",
        "faz": "Banyoda izotermal dönüşüm tamamlanır ve havada soğutulur",
        "hata_notu": "Tuz banyoları korozif olabileceğinden banyo temizliği ve işlem sonrası parça temizliği önemlidir.",
        "t": [0, 20, 40, 46, 82, 110],
        "T": [25, 860, 860, 350, 350, 25],
    },
    {
        "kisa_ad": "Sementasyon",
        "ad": "Sementasyon (Yüzey Sertleştirme)",
        "sicaklik": "850 - 950 °C (CO içeren ortamda difüzyon)",
        "ortam": "Karbon monoksit (CO) içeren fırın atmosferi",
        "ortam_renk": "#f97316",
        "faz": "Düşük karbonlu çeliğin yüzeyine karbon emdirilerek sert yüzey tabakası oluşturulur",
        "hata_notu": "Atmosfer düşük karbonluysa dekarbürizasyon (düşük sertlik), fazla yüksekse aşırı karbürizasyon (artık ostenit) oluşur.",
        "t": [0, 22, 75, 95, 115],
        "T": [25, 910, 910, 400, 25],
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

fig = plt.figure(figsize=(14, 7.4))
fig.canvas.manager.set_window_title("Isıl İşlem ve Soğutma Öğretici Animasyonu")

ax_sim = fig.add_axes([0.04, 0.28, 0.39, 0.62])
ax_graf = fig.add_axes([0.49, 0.28, 0.47, 0.62])

ax_sim.set_xlim(0, 10)
ax_sim.set_ylim(0, 10)
ax_sim.set_xticks([])
ax_sim.set_yticks([])
ax_sim.set_title("Isıtma - Bekleme - Soğutma Hücresi", color="#f8fafc", fontsize=11.5, fontweight="bold")

tank = Rectangle((1.8, 0.8), 6.4, 3.6, facecolor="#38bdf8", edgecolor="#94a3b8", linewidth=2, alpha=0.35)
ax_sim.add_patch(tank)
parca = Rectangle((4.1, 3.8), 1.8, 3.6, facecolor="#64748b", edgecolor="#f8fafc", linewidth=1.5)
ax_sim.add_patch(parca)
aski = ax_sim.plot([5.0, 5.0], [7.4, 9.6], color="#cbd5e1", linewidth=2)[0]

txt_sic = ax_sim.text(0.4, 9.1, "", fontsize=11, fontweight="bold", color="#fb923c")
txt_ort = ax_sim.text(0.4, 8.3, "", fontsize=9, color="#e2e8f0")
txt_ad_ic = ax_sim.text(5.0, 0.25, "", fontsize=9.5, ha="center", color="#cbd5e1")

cizgi_arka, = ax_graf.plot([], [], color="#475569", linewidth=2, linestyle="--", alpha=0.7)
cizgi_canli, = ax_graf.plot([], [], color="#f97316", linewidth=3)
nokta, = ax_graf.plot([], [], "o", color="#fef08a", markersize=9, markeredgecolor="#ea580c")
ax_graf.set_title("Zaman - Sıcaklık Çevrim Eğrisi", fontsize=11.5, fontweight="bold")
ax_graf.set_xlabel("Zaman (t - temsili)")
ax_graf.set_ylabel("Sıcaklık (T - °C)")
ax_graf.grid(True, linestyle=":", alpha=0.35)

txt_ozet = fig.text(
    0.04, 0.135, "", fontsize=9, color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.5", facecolor="#1e293b", edgecolor="#334155")
)

durum = {
    "idx": 0,
    "frame": 0,
    "t_dizi": None,
    "T_dizi": None,
}


def islem_yukle(idx):
    durum["idx"] = idx
    durum["frame"] = 0
    veri = ISLEMLER[idx]

    t_ham = np.array(veri["t"], dtype=float)
    T_ham = np.array(veri["T"], dtype=float)
    durum["t_dizi"] = np.linspace(t_ham[0], t_ham[-1], 180)
    durum["T_dizi"] = np.interp(durum["t_dizi"], t_ham, T_ham)

    ax_graf.set_xlim(0, t_ham[-1] * 1.03)
    ax_graf.set_ylim(0, max(1050, T_ham.max() + 120))
    cizgi_arka.set_data(t_ham, T_ham)
    cizgi_canli.set_data([], [])
    nokta.set_data([], [])

    tank.set_facecolor(veri["ortam_renk"])
    txt_ort.set_text(f"Ortam: {veri['ortam']}")
    txt_ad_ic.set_text(veri["ad"])
    txt_ozet.set_text(
        f"Sıcaklık: {veri['sicaklik']}   |   Yapı / Etki: {veri['faz']}\n"
        f"Dikkat / Hata Kaynakları: {veri['hata_notu']}"
    )


def guncelle(_):
    durum["frame"] = (durum["frame"] + 1) % len(durum["t_dizi"])
    k = durum["frame"]
    t_an = durum["t_dizi"][: k + 1]
    T_an = durum["T_dizi"][: k + 1]
    T_simdi = T_an[-1]

    cizgi_canli.set_data(t_an, T_an)
    nokta.set_data([t_an[-1]], [T_simdi])

    parca.set_facecolor(sicaklik_rengi(T_simdi))
    dalis = 3.8 - 1.9 * (np.clip((T_simdi - 25) / 850.0, 0, 1)) if k > 70 else 4.0
    parca.set_y(dalis)
    aski.set_ydata([dalis + 3.6, 9.6])

    safha = "Isıtma" if k < 45 else ("Bekleme" if k < 95 else "Soğutma")
    txt_sic.set_text(f"Parça: {T_simdi:.0f} °C  ({safha})")
    return cizgi_canli, nokta, parca, aski, txt_sic, txt_ort, txt_ad_ic


butonlar = []
genislik = 0.095
for i, item in enumerate(ISLEMLER):
    ax_b = fig.add_axes([0.04 + i * (genislik + 0.006), 0.045, genislik, 0.055])
    btn = Button(ax_b, item["kisa_ad"], color="#1e293b", hovercolor="#334155")
    btn.label.set_color("#f8fafc")
    btn.label.set_fontsize(7.8)
    btn.on_clicked(lambda event, ix=i: islem_yukle(ix))
    butonlar.append(btn)

islem_yukle(0)
ani = FuncAnimation(fig, guncelle, interval=45, blit=False, cache_frame_data=False)
plt.show()
```[cite: 2, 20]

Bu kodu `app.py` içine yapıştırıp kaydettikten sonra, depoyu GitHub'a göndermek için şu komutları çalıştırabilirsin:
```bash
git add .
git commit -m "Isil islem ogretici animasyonu eklendi"
git branch -M main
git push -u origin main