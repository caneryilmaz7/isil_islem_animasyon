import math
import numpy as np
import pygame

ISLEMLER = [
    {
        "ad": "Su Verme",
        "hedef_T": 860,
        "isitma_baz": 12.0,
        "bekleme_baz": 14.0,
        "ideal": ["Tuzlu Su", "Soğuk Su", "Yağ Banyosu"],
        "riskli": ["Sıvı Tuz Banyosu", "Kurşun Banyosu"],
        "mikroyapi": "Martenzit (Yüksek sertlik)",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~860 °C'ye ısıt",
            "3. Bekletme Tezgâhında sıcaklığı eşitle",
            "4. Şekil [G] + uygun havuzda [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Yüksek sertlik için soğuma hızı uygun.",
        "uygunsuz_not": "Yavaş soğuma martenzit oluşumunu engeller.",
    },
    {
        "ad": "Normalizasyon",
        "hedef_T": 870,
        "isitma_baz": 11.0,
        "bekleme_baz": 14.0,
        "ideal": ["Durgun Hava"],
        "riskli": ["Yağ Banyosu", "Fırın İçinde Soğutma"],
        "mikroyapi": "İnce Perlit + Ferrit",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~870 °C'ye ısıt",
            "3. Bekletme Tezgâhında homojenleştir",
            "4. Şekil [G] + Durgun Havada [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Homojen tane yapısı ve dengeli dayanım sağlanır.",
        "uygunsuz_not": "Suda çatlama riski; fırında kaba tane oluşur.",
    },
    {
        "ad": "Menevişleme",
        "hedef_T": 420,
        "isitma_baz": 8.0,
        "bekleme_baz": 12.0,
        "ideal": ["Durgun Hava", "Yağ Banyosu", "Kurşun Banyosu"],
        "riskli": ["Fırın İçinde Soğutma"],
        "mikroyapi": "Meneviş Martenziti (Tokluk artışı)",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~420 °C'ye ısıt",
            "3. Bekletme Tezgâhında gerilmeyi rahatlat",
            "4. Şekil [G] + uygun ortamda [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Gevrelik azalır, sertlik-tokluk dengelenir.",
        "uygunsuz_not": "Hatalı soğuma tokluğu veya sertliği olumsuz etkiler.",
    },
    {
        "ad": "Yumuşatma Tavı",
        "hedef_T": 760,
        "isitma_baz": 13.0,
        "bekleme_baz": 20.0,
        "ideal": ["Fırın İçinde Soğutma"],
        "riskli": ["Durgun Hava"],
        "mikroyapi": "Kaba Perlit + Ferrit (Yumuşak)",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~760 °C'ye ısıt",
            "3. Bekletme Tezgâhında karbür irileşmesini bekle",
            "4. Şekil [G] + Fırın İçinde [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Talaşlı işleme için uygun yumuşaklık sağlanır.",
        "uygunsuz_not": "Hızlı soğuma sertliği artırır, işlemeyi zorlaştırır.",
    },
    {
        "ad": "Küreselleştirme",
        "hedef_T": 700,
        "isitma_baz": 10.0,
        "bekleme_baz": 24.0,
        "ideal": ["Fırın İçinde Soğutma"],
        "riskli": ["Durgun Hava"],
        "mikroyapi": "Küresel Karbürler (Yüksek süneklik)",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~700 °C'ye ısıt",
            "3. Bekletme Tezgâhında uzun süre beklet",
            "4. Şekil [G] + Fırın İçinde [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Süneklik ve şekillendirilebilirlik artar.",
        "uygunsuz_not": "Hızlı soğuma küreselleşmeyi engeller.",
    },
    {
        "ad": "Gerilim Giderme",
        "hedef_T": 580,
        "isitma_baz": 9.0,
        "bekleme_baz": 10.0,
        "ideal": ["Fırın İçinde Soğutma", "Durgun Hava"],
        "riskli": ["Yağ Banyosu"],
        "mikroyapi": "Dönüşümsüz Gerilme Azalımı",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~580 °C'ye ısıt",
            "3. Bekletme Tezgâhında iç gerilmeleri azalt",
            "4. Şekil [G] + kontrollü soğutma [E]",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Boyutsal kararlılık korunur.",
        "uygunsuz_not": "Ani soğuma yeni ısıl gerilme doğurabilir.",
    },
    {
        "ad": "Martemperleme",
        "hedef_T": 860,
        "isitma_baz": 11.5,
        "bekleme_baz": 16.0,
        "ideal": ["Sıvı Tuz Banyosu", "Kurşun Banyosu"],
        "riskli": ["Yağ Banyosu"],
        "mikroyapi": "Martenzit (Düşük çarpılma)",
        "asamalar": [
            "1. İSG [B] ile ekipman giy, tezgâhtan çeliği [E] ile al",
            "2. Isıtma Fırınında ~860 °C'ye ısıt",
            "3. Bekletme Tezgâhında sıcaklığı eşitle",
            "4. Şekil [G] + Tuz/Kurşun banyoda [E] soğut",
            "5. Bitmiş Ürün Rafına [E] yerleştir",
        ],
        "uygun_not": "Çarpılma ve çatlama riski azalır.",
        "uygunsuz_not": "Doğrudan sert şokta çarpılma artar.",
    },
]

SOGUTMA_ORTAMLARI = [
    {"ad": "Tuzlu Su", "renk": (48, 128, 178), "sure_katsayi": 0.65, "not": "Çok hızlı; yüksek ısıl şok riski"},
    {"ad": "Soğuk Su", "renk": (36, 108, 168), "sure_katsayi": 1.00, "not": "Hızlı; standart su verme"},
    {"ad": "Yağ Banyosu", "renk": (182, 126, 28), "sure_katsayi": 1.85, "not": "Dengeli; düşük çarpılma"},
    {"ad": "Sıvı Tuz Banyosu", "renk": (176, 74, 82), "sure_katsayi": 2.30, "not": "Banyo soğutması; martemperleme"},
    {"ad": "Kurşun Banyosu", "renk": (118, 124, 134), "sure_katsayi": 2.05, "not": "Yüksek ısıl iletkenlik; homojen banyo soğutması"},
    {"ad": "Durgun Hava", "renk": (96, 104, 114), "sure_katsayi": 4.20, "not": "Sakin hava; normalizasyon/meneviş"},
    {"ad": "Fırın İçinde Soğutma", "renk": (164, 78, 36), "sure_katsayi": 9.50, "not": "Çok yavaş; yumuşatma/küreselleştirme"},
]

ISG_URUNLERI = [
    {"id": "baret", "ad": "Baret", "y": -3.15, "z": 1.82, "renk": (236, 194, 58)},
    {"id": "tulum", "ad": "İş Tulumu", "y": -1.95, "z": 1.62, "renk": (52, 84, 124)},
    {"id": "yelek", "ad": "Reflektörlü Yelek", "y": -0.75, "z": 1.66, "renk": (228, 198, 56)},
    {"id": "gozluk", "ad": "Koruyucu Gözlük", "y": 0.45, "z": 1.72, "renk": (132, 206, 232)},
    {"id": "maske", "ad": "Solunum Maskesi", "y": 1.65, "z": 1.68, "renk": (78, 134, 186)},
    {"id": "eldiven", "ad": "İş Eldiveni", "y": 2.80, "z": 1.56, "renk": (196, 86, 98)},
    {"id": "ayakkabi", "ad": "İş Ayakkabısı", "y": 3.85, "z": 1.44, "renk": (62, 74, 92)},
]

CELIKLER = [
    ("C45", "CR: Düşük Cr (İmalat)", "Karbonlu Islah Çeliği (Mil, dişli, makine elemanı)"),
    ("42CrMo4", "CR: ~%1 Cr-Mo", "Krom-Molibden Islah Çeliği (Ağır yük milleri ve dişliler)"),
    ("100Cr6", "CR: ~%1.5 Cr", "Kromlu Rulman Çeliği (Yüksek sertlik ve aşınma direnci)"),
    ("X210Cr12", "CR: ~%12 Cr", "Yüksek Kromlu Soğuk İş Takım Çeliği (Kesme/bükme kalıbı)"),
    ("16MnCr5", "CR: ~%1 Cr", "Sementasyon Çeliği (Sert kabuk, tok çekirdek dişli/pim)"),
    ("51CrV4", "CR: ~%1 Cr-V", "Krom-Vanadyum Yay Çeliği (Yüksek elastikiyet ve yorulma dayanımı)"),
    ("X46Cr13", "CR: ~%13 Cr", "Martenzitik Paslanmaz Çelik (Korozyon dirençli bıçak/valf)"),
    ("34CrNiMo6", "CR: ~%1.5 Cr-Ni-Mo", "Yüksek Dayanımlı Alaşımlı Islah Çeliği (Krank/şaft)"),
    ("C60", "CR: Az/İz Cr", "Orta-Yüksek Karbonlu Çelik (Genel makine ve yay parçası)"),
    ("105WCr6", "CR: ~%1 Cr-W", "Wolfram-Krom Takım Çeliği (Hassas ölçüm ve kesici takım)"),
]

SEKILLER = [
    "Ham Blok",
    "Mil Taslağı",
    "Dişli Taslağı",
    "Lama",
    "Kama",
    "Burç",
    "Flanş",
    "Eksantrik Mili",
]

KESITLER = [
    ("İnce (20 mm)", 0.85),
    ("Orta (50 mm)", 1.00),
    ("Kalın (100 mm)", 1.30),
]

ZAMAN_OLCEKLERI = [1.0, 5.0, 15.0]

ODA_X_MIN, ODA_X_MAX = -8.0, 8.0
ODA_Y_MIN, ODA_Y_MAX = -7.0, 7.0
DUVAR_Z = 2.75

ANTRASIT = (54, 60, 68)
ANTRASIT_KOYU = (36, 40, 46)
TEZGAH_UST = (86, 92, 100)
GRI_DUVAR = (74, 79, 86)
GRI_CATI = (54, 58, 64)

KIR_LEKELERI = [
    (-4.8, 2.2, 0.72, (32, 35, 40)),
    (-1.4, 1.8, 0.58, (30, 33, 38)),
    (2.6, 2.5, 0.80, (34, 37, 42)),
    (-3.2, -0.6, 0.65, (31, 34, 39)),
    (0.8, -1.2, 0.76, (32, 35, 40)),
    (4.4, -0.8, 0.62, (31, 34, 39)),
    (-5.5, -4.1, 0.55, (33, 36, 41)),
    (3.1, -4.4, 0.68, (31, 34, 39)),
]

EKIPMANLAR = [
    {"id": "tezgah", "ad": "1. Malzeme Tezgâhı", "aciklama": "[E] ile al/bırak; seçili ham malzeme buradan alınır.", "tip": "masa", "x": -5.6, "y": 4.4, "w": 1.65, "d": 0.95, "h": 0.84, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "firin", "ad": "2. Isıtma Fırını", "aciklama": "[E] ile koy/al; parça fırın içine yerleşir, süre dolunca durur.", "tip": "firin", "x": -2.8, "y": 4.5, "w": 1.75, "d": 1.15, "h": 1.42, "renk": (118, 66, 44), "ortam_idx": None},
    {"id": "bekleme", "ad": "3. Bekletme Tezgâhı", "aciklama": "[E] ile koy/al; süre dolunca bekletme süresinin sayımı durur.", "tip": "bekleme", "x": 0.0, "y": 4.5, "w": 1.65, "d": 0.95, "h": 0.86, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "sekil", "ad": "4. Şekil Verme Tezgâhı", "aciklama": "[E] ile koy/al | Tezgâhtaki parçada [G] ile şekil değiştir.", "tip": "sekil", "x": 2.9, "y": 4.4, "w": 1.65, "d": 1.05, "h": 1.05, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "raf", "ad": "5. Bitmiş Ürün Rafı", "aciklama": "[E] ile işlenen parçayı rafa bırak (rafta kalır).", "tip": "raf", "x": 5.8, "y": 4.3, "w": 1.65, "d": 0.95, "h": 0.90, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "sog_0", "ad": "Tuzlu Su Havuzu", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -6.3, "y": -2.3, "w": 1.38, "d": 1.20, "h": 0.78, "renk": (48, 128, 178), "ortam_idx": 0},
    {"id": "sog_1", "ad": "Soğuk Su Havuzu", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -4.2, "y": -2.3, "w": 1.38, "d": 1.20, "h": 0.78, "renk": (36, 108, 168), "ortam_idx": 1},
    {"id": "sog_2", "ad": "Yağ Banyosu Havuzu", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -2.1, "y": -2.3, "w": 1.38, "d": 1.20, "h": 0.78, "renk": (182, 126, 28), "ortam_idx": 2},
    {"id": "sog_3", "ad": "Sıvı Tuz Banyosu", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": 2.1, "y": -2.3, "w": 1.38, "d": 1.20, "h": 0.78, "renk": (176, 74, 82), "ortam_idx": 3},
    {"id": "sog_4", "ad": "Kurşun Banyosu", "aciklama": "[E] ile dolu kurşun havuzuna koy/al.", "tip": "tank", "x": 4.2, "y": -2.3, "w": 1.38, "d": 1.20, "h": 0.78, "renk": (118, 124, 134), "ortam_idx": 4},
    {"id": "sog_5", "ad": "Durgun Hava Masası", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "masa", "x": 6.1, "y": -2.3, "w": 1.32, "d": 1.10, "h": 0.84, "renk": ANTRASIT, "ortam_idx": 5},
    {"id": "sog_6", "ad": "Fırın İçinde Soğutma", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "firin", "x": 6.1, "y": 0.6, "w": 1.32, "d": 1.10, "h": 1.24, "renk": (118, 68, 46), "ortam_idx": 6},
]

DEKOR_NESNELER = [
    {"ad": "Yedek Silindir Blok (Dekor)", "x": -6.5, "y": 5.9, "w": 0.9, "d": 0.9, "h": 1.35, "renk": (68, 74, 82), "tip": "silindir"},
    {"ad": "Basınçlı Tüp Grubu (Dekor)", "x": -4.2, "y": 6.0, "w": 0.75, "d": 0.75, "h": 1.55, "renk": (74, 88, 80), "tip": "silindir"},
    {"ad": "Kablo Makarası (Dekor)", "x": 1.5, "y": 6.0, "w": 1.0, "d": 1.0, "h": 0.95, "renk": (108, 86, 58), "tip": "silindir"},
    {"ad": "Ağır Döküm Palet (Dekor)", "x": 4.5, "y": 6.0, "w": 1.2, "d": 0.85, "h": 0.65, "renk": (64, 70, 78), "tip": "kutu"},
]


def ses_sistemi_kur():
    sesler = {"firin": None, "cekic": None, "cos": None, "adim": None}
    try:
        pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=1024)
        pygame.mixer.init()
        sr = 22050
        rng = np.random.default_rng(2026)

        t_f = np.linspace(0, 3.2, int(sr * 3.2), endpoint=False)
        zarf_f = np.minimum(1.0, t_f / 0.25) * np.minimum(1.0, (3.2 - t_f) / 0.25)
        ugultu = (
            0.42 * np.sin(2 * np.pi * 58 * t_f)
            + 0.24 * np.sin(2 * np.pi * 116 * t_f)
            + 0.12 * np.sin(2 * np.pi * 174 * t_f)
        )
        alev = 0.16 * np.convolve(rng.standard_normal(len(t_f)), np.ones(28) / 28, mode="same")
        mono_f = np.clip((ugultu + alev) * zarf_f * 32767, -32767, 32767).astype(np.int16)
        sesler["firin"] = pygame.sndarray.make_sound(np.column_stack((mono_f, mono_f)))

        t_k = np.linspace(0, 0.44, int(sr * 0.44), endpoint=False)
        env1 = np.exp(-np.maximum(0.0, t_k - 0.04) * 26.0) * (1.0 - np.exp(-np.maximum(0.0, t_k - 0.04) * 260.0))
        env2 = np.exp(-np.maximum(0.0, t_k - 0.22) * 26.0) * (1.0 - np.exp(-np.maximum(0.0, t_k - 0.22) * 260.0))
        tok1 = env1 * (0.95 * np.sin(2 * np.pi * 165 * t_k) + 0.55 * np.sin(2 * np.pi * 310 * t_k))
        tok2 = env2 * (0.90 * np.sin(2 * np.pi * 155 * t_k) + 0.50 * np.sin(2 * np.pi * 295 * t_k))
        tok_gurultu = 0.22 * (env1 + env2) * rng.standard_normal(len(t_k))
        mono_k = np.clip((tok1 + tok2 + tok_gurultu) * 32767, -32767, 32767).astype(np.int16)
        sesler["cekic"] = pygame.sndarray.make_sound(np.column_stack((mono_k, mono_k)))

        t_c = np.linspace(0, 1.0, int(sr * 1.0), endpoint=False)
        zarf_c = np.exp(-t_c * 1.5) * (1.0 - np.exp(-t_c * 40.0))
        gurultu_c = rng.standard_normal(len(t_c))
        cos_dalga = np.diff(np.concatenate(([0.0], gurultu_c)))
        cos_dalga = cos_dalga / (np.max(np.abs(cos_dalga)) + 1e-6)
        mono_c = np.clip(cos_dalga * zarf_c * 0.72 * 32767, -32767, 32767).astype(np.int16)
        sesler["cos"] = pygame.sndarray.make_sound(np.column_stack((mono_c, mono_c)))

        t_a = np.linspace(0, 0.11, int(sr * 0.11), endpoint=False)
        zarf_a = np.exp(-t_a * 48.0) * (1.0 - np.exp(-t_a * 320.0))
        adim_s = zarf_a * (0.55 * np.sin(2 * np.pi * 125 * t_a) + 0.22 * rng.standard_normal(len(t_a)))
        mono_a = np.clip(adim_s * 0.65 * 32767, -32767, 32767).astype(np.int16)
        sesler["adim"] = pygame.sndarray.make_sound(np.column_stack((mono_a, mono_a)))
    except Exception:
        pass
    return sesler


def sicaklik_rengi(T):
    oran = float(np.clip((T - 25.0) / 900.0, 0.0, 1.0))
    r = int(138 + 112 * min(1.0, oran * 1.35))
    g = int(142 * (1.0 - oran) + 128 * (oran ** 1.8))
    b = int(148 * (1.0 - oran) + 22 * (oran ** 2.3))
    return (int(np.clip(r, 0, 255)), int(np.clip(g, 0, 255)), int(np.clip(b, 0, 255)))


def golgele(renk, mesafe):
    f = float(np.clip(1.0 / (1.0 + mesafe * 0.045), 0.56, 1.0))
    return (int(renk[0] * f), int(renk[1] * f), int(renk[2] * f))


def panel_ciz(ekran, rect, alfa=228, kenar_renk=(115, 124, 134)):
    yuzey = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    yuzey.fill((18, 21, 25, alfa))
    ekran.blit(yuzey, rect.topleft)
    pygame.draw.rect(ekran, kenar_renk, rect, 2, border_radius=6)


def cubuk_ciz(ekran, x, y, w, h, oran, dolgu_renk):
    oran = float(np.clip(oran, 0.0, 1.0))
    pygame.draw.rect(ekran, (36, 40, 46), (x, y, w, h), border_radius=3)
    if oran > 0.0:
        pygame.draw.rect(ekran, dolgu_renk, (x, y, int(w * oran), h), border_radius=3)
    pygame.draw.rect(ekran, (104, 110, 118), (x, y, w, h), 1, border_radius=3)


def yon_adi(yaw_rad):
    deg = (math.degrees(yaw_rad) % 360.0 + 360.0) % 360.0
    if 67.5 <= deg < 112.5:
        return "KUZEY", int(deg)
    if 112.5 <= deg < 157.5:
        return "KUZEYBATI", int(deg)
    if 157.5 <= deg < 202.5:
        return "BATI", int(deg)
    if 202.5 <= deg < 247.5:
        return "GÜNEYBATI", int(deg)
    if 247.5 <= deg < 292.5:
        return "GÜNEY", int(deg)
    if 292.5 <= deg < 337.5:
        return "GÜNEYDOĞU", int(deg)
    if deg >= 337.5 or deg < 22.5:
        return "DOĞU", int(deg)
    return "KUZEYDOĞU", int(deg)


def main():
    sesler = ses_sistemi_kur()
    pygame.init()

    info = pygame.display.Info()
    tam_w, tam_h = info.current_w, info.current_h
    pencere_w, pencere_h = 1366, 768
    tam_ekran = False

    ekran = pygame.display.set_mode((pencere_w, pencere_h), pygame.RESIZABLE)
    fps_w, fps_h = ekran.get_size()
    pygame.display.set_caption("YILMAZ STEEL — Isıl İşlem ve Şekil Verme Simülasyonu ([Alt+Enter] Tam Ekran)")
    saat = pygame.time.Clock()

    fare_kilitli = True
    pygame.event.set_grab(True)
    pygame.mouse.set_visible(False)
    pygame.mouse.get_rel()
    pygame.mouse.set_pos(fps_w // 2, fps_h // 2)

    font_odul_baslik = pygame.font.SysFont("segoeui", 30, bold=True)
    font_odul_alt = pygame.font.SysFont("segoeui", 22, bold=True)
    font_puan = pygame.font.SysFont("segoeui", 20, bold=True)
    font_baslik = pygame.font.SysFont("segoeui", 16, bold=True)
    font_normal = pygame.font.SysFont("segoeui", 14)
    font_kucuk = pygame.font.SysFont("segoeui", 12)

    font_f1_baslik = pygame.font.SysFont("segoeui", 18, bold=True)
    font_f1_normal = pygame.font.SysFont("segoeui", 15, bold=True)
    font_f1_kucuk = pygame.font.SysFont("segoeui", 14)

    px, py = 0.0, -3.6
    yaw = math.pi / 2.0
    pitch = 0.06
    fov = math.pi / 2.35
    odak = (fps_w * 0.5) / math.tan(fov * 0.5)
    pz = 0.0
    vz = 0.0
    egilme_oran = 0.0
    yurume_faz = 0.0
    son_adim_sayaci = 0.0
    darbe_etkisi = 0.0

    inceleme_yaw = math.pi
    inceleme_pitch = 0.12

    tps_modu = True

    near_z = 0.15
    kapi_acik = False
    zaman_sayaci = 0.0
    firin_ses_sayac = 0.0
    cos_ses_sayac = 0.0

    celik_idx = 0
    islem_idx = 0
    ortam_idx = 0
    kesit_idx = 1
    sekil_idx = 0
    zaman_idx = 1
    simulasyon_aktif = True

    f1_panel_acik = True
    odul_ekrani_acik = False

    puan = 0
    giyili_isg = set()

    gorev_1_tamam = False
    gorev_2_tamam = False
    gorev_3_tamam = False
    sekil_degistirildi_bu_tur = False
    isil_sogutma_tamamlandi_bu_tur = False
    odul_kazanildi = False

    parca_konum = "tezgah"
    parca_T = 25.0
    raftaki_parcalar = []

    isitma_gecen = 0.0
    bekleme_gecen = 0.0
    soguma_gecen = 0.0
    son_isitma_sure = 0.0

    isitma_tamam = False
    bekleme_tamam = False
    soguma_tamam = False

    mesaj = "Sivil başlangıç! [Alt+Enter] Tam Ekran, [Alt+Mouse] 360° İncele, [F] TPS/FPS, [B] İSG giy."

    def ses_cal(anahtar):
        snd = sesler.get(anahtar)
        if snd:
            try:
                snd.play()
            except Exception:
                pass

    def gorevleri_kontrol_et():
        nonlocal gorev_1_tamam, gorev_2_tamam, gorev_3_tamam, puan
        nonlocal odul_kazanildi, odul_ekrani_acik, mesaj
        if not gorev_1_tamam and len(giyili_isg) >= 3:
            gorev_1_tamam = True
            puan += 40
            mesaj = "GÖREV 1 TAMAM (+40 Puan)! İSG koruman hazır."

        if not gorev_2_tamam and sekil_degistirildi_bu_tur and isil_sogutma_tamamlandi_bu_tur:
            gorev_2_tamam = True
            puan += 60
            mesaj = "GÖREV 2 TAMAM (+60 Puan)! Şekil verme ve soğutma tamamlandı."

        if not gorev_3_tamam and len(raftaki_parcalar) >= 1:
            gorev_3_tamam = True
            puan += 80
            mesaj = "GÖREV 3 TAMAM (+80 Puan)! Ürün rafa yerleştirildi."

        if gorev_1_tamam and gorev_2_tamam and gorev_3_tamam and not odul_kazanildi:
            odul_kazanildi = True
            odul_ekrani_acik = True
            puan += 100
            mesaj = "TEBRİKLER! TÜM GÖREVLER TAMAMLANDI — ÖDÜL: ÇİFT MAAŞ ([Esc] ile kapat)"

    def carpisma_var_mi(nx, ny, yaricap=0.35):
        if nx - yaricap < ODA_X_MIN + 0.25 or nx + yaricap > ODA_X_MAX - 0.25:
            return True
        if ny - yaricap < ODA_Y_MIN + 0.25 or ny + yaricap > ODA_Y_MAX - 0.25:
            if kapi_acik and abs(nx) < 1.05 and ny - yaricap < ODA_Y_MIN + 0.25 and ny > ODA_Y_MIN - 1.2:
                return False
            return True
        for eq in EKIPMANLAR:
            hx = eq["w"] * 0.5 + yaricap
            hy = eq["d"] * 0.5 + yaricap
            if abs(nx - eq["x"]) < hx and abs(ny - eq["y"]) < hy:
                return True
        for dk in DEKOR_NESNELER:
            hx = dk["w"] * 0.5 + yaricap
            hy = dk["d"] * 0.5 + yaricap
            if abs(nx - dk["x"]) < hx and abs(ny - dk["y"]) < hy:
                return True
        return False

    def ekran_modunu_guncelle(yeni_tam_ekran, w_hedef=None, h_hedef=None):
        nonlocal tam_ekran, ekran, fps_w, fps_h, odak
        tam_ekran = yeni_tam_ekran
        if tam_ekran:
            ekran = pygame.display.set_mode((tam_w, tam_h), pygame.FULLSCREEN)
        else:
            w_use = w_hedef if w_hedef else pencere_w
            h_use = h_hedef if h_hedef else pencere_h
            ekran = pygame.display.set_mode((w_use, h_use), pygame.RESIZABLE)
        fps_w, fps_h = ekran.get_size()
        odak = (fps_w * 0.5) / math.tan(fov * 0.5)
        if fare_kilitli:
            pygame.mouse.set_pos(fps_w // 2, fps_h // 2)
            pygame.mouse.get_rel()

    def aktif_islem():
        return ISLEMLER[islem_idx]

    def aktif_ortam():
        return SOGUTMA_ORTAMLARI[ortam_idx]

    def aktif_kesit():
        return KESITLER[kesit_idx]

    def hedef_isitma_suresi():
        return round(aktif_islem()["isitma_baz"] * aktif_kesit()[1], 1)

    def hedef_bekleme_suresi():
        return round(aktif_islem()["bekleme_baz"] * aktif_kesit()[1], 1)

    def hedef_soguma_suresi(ort):
        return round(12.0 * aktif_kesit()[1] * ort["sure_katsayi"], 1)

    def aktif_asama_indeksi():
        if parca_konum == "tezgah" or (parca_konum == "elde" and isitma_gecen == 0.0 and bekleme_gecen == 0.0 and soguma_gecen == 0.0):
            return 0
        if parca_konum == "firin":
            return 1
        if parca_konum == "bekleme":
            return 2
        if parca_konum == "tank" or soguma_gecen > 0.0:
            return 3
        return 4

    def muhendislik_durumu():
        isl = aktif_islem()
        ort = aktif_ortam()
        if parca_konum == "tank" and parca_T < 120.0:
            return "UYARI: ISITILMADAN SOĞUTMA", (224, 112, 112), "Önce fırında ısıtma yapılmadan soğutma başlatıldı."
        if ort["ad"] in isl["ideal"]:
            if kesit_idx == 2 and ort["ad"] in ("Tuzlu Su", "Soğuk Su"):
                return "DİKKAT: ÇARPILMA RİSKİ", (228, 184, 72), "Kalın kesitte hızlı soğuma çarpılma/çatlama riski doğurur."
            return "UYGUN MÜHENDİSLİK", (118, 204, 138), isl["uygun_not"]
        if ort["ad"] in isl["riskli"]:
            return "RİSKLİ / SINIRDA", (228, 184, 72), ort["not"]
        return "UYGUN DEĞİL", (224, 112, 112), isl["uygunsuz_not"]

    def yakin_ekipman():
        en_yakin = None
        en_kucuk_d = 2.45
        for eq in EKIPMANLAR:
            d = math.hypot(eq["x"] - px, eq["y"] - py)
            if d < en_kucuk_d:
                en_kucuk_d = d
                en_yakin = eq
        return en_yakin

    def yakin_isg_urunu():
        en_yakin = None
        en_kucuk_d = 3.10
        for isg in ISG_URUNLERI:
            d = math.hypot((ODA_X_MIN + 0.15) - px, isg["y"] - py)
            if d < en_kucuk_d:
                en_kucuk_d = d
                en_yakin = isg
        return en_yakin

    def isg_giy_veya_cikar():
        nonlocal puan, mesaj
        isg = yakin_isg_urunu()
        if not isg:
            mesaj = "İSG ekipmanını [B] ile giyip çıkarmak için batı duvarındaki İSG ürünlerine yaklaş."
            return
        iid = isg["id"]
        if iid not in giyili_isg:
            giyili_isg.add(iid)
            puan += 15
            mesaj = f"[B] ile '{isg['ad']}' ÜZERİNE GİYİLDİ (+15 Puan)! ({len(giyili_isg)}/{len(ISG_URUNLERI)} KKD giyili)"
        else:
            giyili_isg.remove(iid)
            mesaj = f"[B] ile '{isg['ad']}' çıkarıldı."
        gorevleri_kontrol_et()

    def degerlendir(ort):
        nonlocal puan, mesaj, isil_sogutma_tamamlandi_bu_tur
        isl = aktif_islem()
        if ort["ad"] in isl["ideal"]:
            puan += 50
            isil_sogutma_tamamlandi_bu_tur = True
            mesaj = "UYGUN SOĞUTMA (+50 Puan)! [E] ile alıp tezgâha veya rafa taşı."
        elif ort["ad"] in isl["riskli"]:
            puan += 20
            isil_sogutma_tamamlandi_bu_tur = True
            mesaj = "RİSKLİ SOĞUTMA (+20 Puan). [E] ile alıp tezgâha veya rafa taşı."
        else:
            puan = max(0, puan - 25)
            mesaj = f"UYGUN DEĞİL (-25 Puan)! {isl['uygunsuz_not']} [E] ile al."
        gorevleri_kontrol_et()

    def etkilesim():
        nonlocal parca_konum, parca_T, ortam_idx, sekil_idx, mesaj
        nonlocal isitma_gecen, bekleme_gecen, soguma_gecen, son_isitma_sure
        nonlocal isitma_tamam, bekleme_tamam, soguma_tamam
        nonlocal sekil_degistirildi_bu_tur, isil_sogutma_tamamlandi_bu_tur
        nonlocal firin_ses_sayac, cos_ses_sayac

        eq = yakin_ekipman()
        isl = aktif_islem()
        if not eq:
            mesaj = "İstasyon etkileşimi [E] için bir istasyona yaklaş; İSG için [B] kullan."
            return

        eid = eq["id"]
        if parca_konum == "elde":
            if eid == "tezgah":
                parca_konum = "tezgah"
                mesaj = f"{CELIKLER[celik_idx][0]} Malzeme Tezgâhına bırakıldı. [E] ile geri alabilirsin."
            elif eid == "firin":
                parca_konum = "firin"
                isitma_gecen = 0.0
                isitma_tamam = False
                firin_ses_sayac = 0.0
                ses_cal("firin")
                mesaj = f"Parça fırın içine yerleştirildi; uzun fırın uğultusu başladı ({isl['hedef_T']} °C)."
            elif eid == "bekleme":
                parca_konum = "bekleme"
                bekleme_gecen = 0.0
                bekleme_tamam = False
                mesaj = "Parça Bekletme Tezgâhına kondu; sıcaklık homojenleşiyor."
            elif eid == "sekil":
                parca_konum = "sekil"
                mesaj = "Parça Şekil Verme Tezgâhına kondu! [G] ile tok darbeyle şekil değiştir, [E] ile al."
            elif eid == "raf":
                raftaki_parcalar.append({
                    "celik": CELIKLER[celik_idx][0],
                    "sekil": SEKILLER[sekil_idx],
                    "T": int(round(parca_T, 0)),
                })
                parca_konum = "tezgah"
                parca_T = 25.0
                sekil_idx = 0
                isitma_gecen = 0.0
                bekleme_gecen = 0.0
                soguma_gecen = 0.0
                isitma_tamam = False
                bekleme_tamam = False
                soguma_tamam = False
                sekil_degistirildi_bu_tur = False
                isil_sogutma_tamamlandi_bu_tur = False
                mesaj = "Parça 5. Bitmiş Ürün Rafına yerleştirildi!"
                gorevleri_kontrol_et()
            elif eq["ortam_idx"] is not None:
                ortam_idx = eq["ortam_idx"]
                ort = aktif_ortam()
                parca_konum = "tank"
                soguma_gecen = 0.0
                soguma_tamam = False
                cos_ses_sayac = 0.0
                ses_cal("cos")
                mesaj = f"Parça {ort['ad']} havuzuna kondu; COSSS soğutma sesi aktif!"
        else:
            if eid == "tezgah" and parca_konum == "tezgah":
                parca_konum = "elde"
                mesaj = f"{CELIKLER[celik_idx][0]} alındı! İstediğin istasyona götürüp [E] ile bırak."
            elif eid == "firin" and parca_konum == "firin":
                if isitma_gecen > 0.0:
                    son_isitma_sure = round(isitma_gecen, 1)
                parca_konum = "elde"
                mesaj = f"Parça fırın içinden [E] ile alındı ({son_isitma_sure:.1f} sn ısıtıldı, {parca_T:.0f} °C)."
            elif eid == "bekleme" and parca_konum == "bekleme":
                parca_konum = "elde"
                mesaj = f"Parça bekleme tezgâhından [E] ile alındı ({parca_T:.0f} °C)."
            elif eid == "sekil" and parca_konum == "sekil":
                parca_konum = "elde"
                mesaj = f"{SEKILLER[sekil_idx]} şeklindeki parça tezgâhtan [E] ile alındı."
            elif eq["ortam_idx"] is not None and parca_konum == "tank":
                parca_konum = "elde"
                mesaj = f"Parça soğutma havuzundan [E] ile alındı ({parca_T:.0f} °C)."
            elif eid == "raf":
                mesaj = f"Bitmiş Ürün Rafında {len(raftaki_parcalar)} adet parça duruyor."
            else:
                mesaj = f"{eq['ad']} hazır. Sıcaklık: {parca_T:.0f} °C."

    def sekil_degistir_tezgah():
        nonlocal sekil_idx, mesaj, sekil_degistirildi_bu_tur, puan, darbe_etkisi
        eq = yakin_ekipman()
        if eq and eq["id"] == "sekil" and parca_konum == "sekil":
            ses_cal("cekic")
            darbe_etkisi = 1.0
            sekil_idx = (sekil_idx + 1) % len(SEKILLER)
            if not sekil_degistirildi_bu_tur:
                sekil_degistirildi_bu_tur = True
                puan += 15
            mesaj = f"Tok-tok! [G] ile şekil değiştirildi -> {SEKILLER[sekil_idx]}."
            gorevleri_kontrol_et()
        else:
            mesaj = "Şekil değiştirmek için parçayı 4. Şekil Verme Tezgâhına [E] ile koy ve [G] bas."

    def alt_basili_mi():
        k = pygame.key.get_pressed()
        return bool(k[pygame.K_LALT] or k[pygame.K_RALT])

    def kamera_frame():
        hedef_z = 1.05 - egilme_oran * 0.30 + pz
        if alt_basili_mi():
            r_mesafe = 2.25
            cwx = px + math.cos(inceleme_yaw) * math.cos(inceleme_pitch) * r_mesafe
            cwy = py + math.sin(inceleme_yaw) * math.cos(inceleme_pitch) * r_mesafe
            cwz = hedef_z + math.sin(inceleme_pitch) * r_mesafe

            fx = px - cwx
            fy = py - cwy
            fz = hedef_z - cwz
            boy = math.sqrt(fx * fx + fy * fy + fz * fz) + 1e-6
            fx, fy, fz = fx / boy, fy / boy, fz / boy

            rx = fy * 1.0 - fz * 0.0
            ry = fz * 0.0 - fx * 1.0
            rz = fx * 0.0 - fy * 0.0
            r_boy = math.sqrt(rx * rx + ry * ry + rz * rz) + 1e-6
            rx, ry, rz = rx / r_boy, ry / r_boy, rz / r_boy

            ux = ry * fz - rz * fy
            uy = rz * fx - rx * fz
            uz = rx * fy - ry * fx
            return (cwx, cwy, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

        cos_p, sin_p = math.cos(pitch), math.sin(pitch)
        fx, fy = math.cos(yaw) * cos_p, math.sin(yaw) * cos_p
        fz = sin_p
        rx, ry, rz = math.sin(yaw), -math.cos(yaw), 0.0
        ux = ry * fz - rz * fy
        uy = rz * fx - rx * fz
        uz = rx * fy - ry * fx

        if tps_modu:
            tps_mesafe = 2.35
            tps_yukseklik = 1.88 - egilme_oran * 0.42 + pz
            cwx = px - math.cos(yaw) * tps_mesafe
            cwy = py - math.sin(yaw) * tps_mesafe
            cwz = tps_yukseklik
            return (cwx, cwy, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

        fps_yukseklik = 1.62 - egilme_oran * 0.48 + pz
        return (px, py, fps_yukseklik), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

    def dunyadan_kameraya(wx, wy, wz, frame=None):
        if frame is None:
            frame = kamera_frame()
        (cwx, cwy, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz) = frame
        dx = wx - cwx
        dy = wy - cwy
        dz = wz - cwz
        cam_x = dx * rx + dy * ry + dz * rz
        cam_y = dx * fx + dy * fy + dz * fz
        cam_z = dx * ux + dy * uy + dz * uz
        return (cam_x, cam_y, cam_z)

    def kamera_noktasi(cam_x, cam_y, cam_z):
        if cam_y <= near_z:
            return None
        sx = fps_w * 0.5 + (cam_x / cam_y) * odak
        sy = fps_h * 0.5 - (cam_z / cam_y) * odak
        return (sx, sy)

    # Her çokgeni yönüne bakmaksızın kapalı ve opak çizer
    def kirpilmis_cokgen_ciz(noktalar_3d, renk, frame, kenar_renk=None, kalinlik=1):
        cam_pts = [dunyadan_kameraya(p[0], p[1], p[2], frame) for p in noktalar_3d]
        if not cam_pts:
            return
        clipped = []
        n = len(cam_pts)
        for i in range(n):
            a = cam_pts[i]
            b = cam_pts[(i + 1) % n]
            a_in = a[1] >= near_z
            b_in = b[1] >= near_z
            dy_c = b[1] - a[1]
            if a_in and b_in:
                clipped.append(b)
            elif a_in and not b_in:
                if abs(dy_c) > 1e-6:
                    t = (near_z - a[1]) / dy_c
                    clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
            elif not a_in and b_in:
                if abs(dy_c) > 1e-6:
                    t = (near_z - a[1]) / dy_c
                    clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
                clipped.append(b)

        pts_2d = []
        for cx_c, cy_c, cz_c in clipped:
            if cy_c > near_z * 0.99:
                sx = fps_w * 0.5 + (cx_c / cy_c) * odak
                sy = fps_h * 0.5 - (cz_c / cy_c) * odak
                pts_2d.append((sx, sy))

        if len(pts_2d) >= 3:
            pygame.draw.polygon(ekran, renk, pts_2d)
            if kenar_renk and kalinlik > 0:
                pygame.draw.polygon(ekran, kenar_renk, pts_2d, kalinlik)

    def yuzey_metni_3d_ciz(metin, p_sol_alt, p_sag_alt, p_sag_ust, p_sol_ust, renk, frame):
        c_sa = dunyadan_kameraya(*p_sol_alt, frame)
        c_da = dunyadan_kameraya(*p_sag_alt, frame)
        c_du = dunyadan_kameraya(*p_sag_ust, frame)
        c_su = dunyadan_kameraya(*p_sol_ust, frame)
        if min(c_sa[1], c_da[1], c_du[1], c_su[1]) <= near_z:
            return
        s_sa = kamera_noktasi(*c_sa)
        s_da = kamera_noktasi(*c_da)
        s_du = kamera_noktasi(*c_du)
        s_su = kamera_noktasi(*c_su)
        if not (s_sa and s_da and s_du and s_su):
            return

        gen_px = math.hypot(s_da[0] - s_sa[0], s_da[1] - s_sa[1])
        yuk_px = math.hypot(s_su[0] - s_sa[0], s_su[1] - s_sa[1])
        if gen_px < 12 or yuk_px < 8:
            return

        f_boy = int(np.clip(yuk_px * 0.72, 10, 96))
        fnt = pygame.font.SysFont("segoeui", f_boy, bold=True)
        surf = fnt.render(metin, True, renk)
        if surf.get_width() <= 0 or surf.get_height() <= 0:
            return

        hedef_w = max(8, int(gen_px * 0.90))
        hedef_h = max(6, int(yuk_px * 0.65))
        if surf.get_width() > hedef_w:
            oran = hedef_w / float(surf.get_width())
            surf = pygame.transform.smoothscale(surf, (hedef_w, max(6, int(surf.get_height() * oran))))
        if surf.get_height() > hedef_h:
            oran = hedef_h / float(surf.get_height())
            surf = pygame.transform.smoothscale(surf, (max(8, int(surf.get_width() * oran)), hedef_h))

        merkez_x = (s_sa[0] + s_da[0] + s_du[0] + s_su[0]) * 0.25
        merkez_y = (s_sa[1] + s_da[1] + s_du[1] + s_su[1]) * 0.25
        ekran.blit(surf, (int(merkez_x) - surf.get_width() // 2, int(merkez_y) - surf.get_height() // 2))

    # Kapalı, dolu 3B kutu (ön/arka/yan/üst/alt yüzlerin tamamı dolu çizilir)
    def kutu_3d_ciz(pts_alt_4, pts_ust_4, renk_ust, renk_yan, mesafe, frame, kenar_renk=(24, 28, 34), kalinlik=1):
        u_col = golgele(renk_ust, mesafe)
        y_col = golgele(renk_yan, mesafe)
        d_col = golgele(renk_yan, mesafe + 1.8)
        yuz_listesi = []
        for i in range(4):
            j = (i + 1) % 4
            mer_x = (pts_alt_4[i][0] + pts_alt_4[j][0] + pts_ust_4[j][0] + pts_ust_4[i][0]) * 0.25
            mer_y = (pts_alt_4[i][1] + pts_alt_4[j][1] + pts_ust_4[j][1] + pts_ust_4[i][1]) * 0.25
            mer_z = (pts_alt_4[i][2] + pts_alt_4[j][2] + pts_ust_4[j][2] + pts_ust_4[i][2]) * 0.25
            c_m = dunyadan_kameraya(mer_x, mer_y, mer_z, frame)
            ton = golgele(y_col, abs(i - 1) * 0.7)
            yuz_listesi.append((c_m[1], [pts_alt_4[i], pts_alt_4[j], pts_ust_4[j], pts_ust_4[i]], ton))

        u_mer_x = sum(p[0] for p in pts_ust_4) * 0.25
        u_mer_y = sum(p[1] for p in pts_ust_4) * 0.25
        u_mer_z = sum(p[2] for p in pts_ust_4) * 0.25
        c_u = dunyadan_kameraya(u_mer_x, u_mer_y, u_mer_z, frame)
        yuz_listesi.append((c_u[1], pts_ust_4, u_col))

        d_mer_x = sum(p[0] for p in pts_alt_4) * 0.25
        d_mer_y = sum(p[1] for p in pts_alt_4) * 0.25
        d_mer_z = sum(p[2] for p in pts_alt_4) * 0.25
        c_d = dunyadan_kameraya(d_mer_x, d_mer_y, d_mer_z, frame)
        yuz_listesi.append((c_d[1], list(reversed(pts_alt_4)), d_col))

        for _, pts_y, col_y in sorted(yuz_listesi, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts_y, col_y, frame, kenar_renk, kalinlik)

    def parca_kutu_ciz(cx_w, cy_w, z0, z1, w, d, renk_ust, renk_yan, mesafe, frame):
        hx, hy = w * 0.5, d * 0.5
        a0, a1, a2, a3 = (cx_w - hx, cy_w - hy, z0), (cx_w + hx, cy_w - hy, z0), (cx_w + hx, cy_w + hy, z0), (cx_w - hx, cy_w + hy, z0)
        u0, u1, u2, u3 = (cx_w - hx, cy_w - hy, z1), (cx_w + hx, cy_w - hy, z1), (cx_w + hx, cy_w + hy, z1), (cx_w - hx, cy_w + hy, z1)
        kutu_3d_ciz([a0, a1, a2, a3], [u0, u1, u2, u3], renk_ust, renk_yan, mesafe, frame, (26, 30, 36), 1)

    def silindir_ciz(cx_w, cy_w, z0, z1, r, renk_ust, renk_yan, mesafe, frame, seg=16):
        cwx, cwy, cwz = frame[0]
        alt = [(cx_w + math.cos(2 * math.pi * k / seg) * r, cy_w + math.sin(2 * math.pi * k / seg) * r, z0) for k in range(seg)]
        ust = [(cx_w + math.cos(2 * math.pi * k / seg) * r, cy_w + math.sin(2 * math.pi * k / seg) * r, z1) for k in range(seg)]
        y_col, u_col = golgele(renk_yan, mesafe), golgele(renk_ust, mesafe)

        yan_yuzler = []
        for k in range(seg):
            nk = (k + 1) % seg
            mx = (alt[k][0] + alt[nk][0] + ust[nk][0] + ust[k][0]) * 0.25
            my = (alt[k][1] + alt[nk][1] + ust[nk][1] + ust[k][1]) * 0.25
            mz = (alt[k][2] + alt[nk][2] + ust[nk][2] + ust[k][2]) * 0.25
            c_y = dunyadan_kameraya(mx, my, mz, frame)
            yan_yuzler.append((c_y[1], [alt[k], alt[nk], ust[nk], ust[k]]))

        for _, pts_y in sorted(yan_yuzler, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts_y, y_col, frame, (26, 30, 36), 1)
        kirpilmis_cokgen_ciz(ust, u_col, frame, (150, 158, 168), 1)

    def cokgen_prizma_ciz(cx_w, cy_w, z_alt, h, ofsetler, T, frame, olcek=1.0):
        cwx, cwy, _ = frame[0]
        mesafe = math.hypot(cx_w - cwx, cy_w - cwy)
        alt_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt) for ox, oy in ofsetler]
        ust_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt + h * olcek) for ox, oy in ofsetler]
        u_col = golgele(sicaklik_rengi(T), mesafe)
        y_col = golgele((88, 94, 104), mesafe)
        n = len(ofsetler)
        for i in range(n):
            j = (i + 1) % n
            kirpilmis_cokgen_ciz([alt_pts[i], alt_pts[j], ust_pts[j], ust_pts[i]], y_col, frame, (28, 32, 38), 1)
        kirpilmis_cokgen_ciz(ust_pts, u_col, frame, (220, 226, 232), 2)

    def celik_parca_ciz(cx_w, cy_w, z_alt, T, sekil_adi, frame, olcek=1.0):
        if sekil_adi == "Mil Taslağı":
            pts = [(-0.34, -0.07), (-0.15, -0.10), (0.15, -0.10), (0.34, -0.07),
                   (0.34, 0.07), (0.15, 0.10), (-0.15, 0.10), (-0.34, 0.07)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.12, pts, T, frame, olcek)
        elif sekil_adi == "Dişli Taslağı":
            pts = []
            for k in range(12):
                aci = (2.0 * math.pi * k) / 12.0
                r_ic = 0.15
                r_dis = 0.21 if k % 2 == 0 else 0.16
                pts.append((math.cos(aci) * r_ic, math.sin(aci) * r_ic))
                pts.append((math.cos(aci) * r_dis, math.sin(aci) * r_dis))
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.13, pts, T, frame, olcek)
        elif sekil_adi == "Lama":
            pts = [(-0.36, -0.11), (0.36, -0.11), (0.36, 0.11), (-0.36, 0.11)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.07, pts, T, frame, olcek)
        elif sekil_adi == "Kama":
            pts = [(-0.24, -0.09), (0.04, -0.09), (0.24, -0.05), (0.24, 0.05), (0.04, 0.09), (-0.24, 0.09)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.11, pts, T, frame, olcek)
        elif sekil_adi == "Burç":
            pts = [(math.cos(2 * math.pi * k / 12) * 0.18, math.sin(2 * math.pi * k / 12) * 0.18) for k in range(12)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.18, pts, T, frame, olcek)
        elif sekil_adi == "Flanş":
            pts = [(-0.24, -0.16), (0.24, -0.16), (0.24, 0.16), (-0.24, 0.16)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.08, pts, T, frame, olcek)
        elif sekil_adi == "Eksantrik Mili":
            pts = [(-0.32, -0.08), (-0.08, -0.15), (0.14, -0.14), (0.32, -0.07),
                   (0.32, 0.07), (0.14, 0.09), (-0.08, 0.08), (-0.32, 0.08)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.12, pts, T, frame, olcek)
        else:
            pts = [(-0.20, -0.14), (0.20, -0.14), (0.20, 0.14), (-0.20, 0.14)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.16, pts, T, frame, olcek)

    # FPS görünümünde gerçekçi insan kolu, bileği, avuç içi ve parmakları
    def fps_eldeki_parca_ciz():
        if tps_modu or alt_basili_mi() or parca_konum != "elde":
            return
        salinim_x = math.sin(yurume_faz * 0.5) * 9.0
        salinim_y = abs(math.cos(yurume_faz * 0.5)) * 6.0
        darbe_y = darbe_etkisi * 16.0

        avuc_x = int(fps_w * 0.72 + salinim_x)
        avuc_y = int(fps_h * 0.78 + salinim_y + darbe_y)

        eldivenli = "eldiven" in giyili_isg
        ten_ana = (214, 156, 46) if eldivenli else (176, 128, 96)
        ten_gölge = (164, 116, 28) if eldivenli else (134, 94, 68)
        ten_isik = (232, 178, 64) if eldivenli else (198, 148, 114)

        # Önkol ve içlik/gömlek manşeti
        pygame.draw.polygon(
            ekran,
            (182, 186, 194),
            [(fps_w - 80, fps_h + 12), (fps_w + 20, fps_h + 12), (avuc_x + 56, avuc_y + 42), (avuc_x + 12, avuc_y + 52)],
        )
        pygame.draw.polygon(
            ekran,
            ten_gölge,
            [(avuc_x + 12, avuc_y + 52), (avuc_x + 56, avuc_y + 42), (avuc_x + 42, avuc_y + 12), (avuc_x - 4, avuc_y + 18)],
        )

        # Avuç içi
        avuc_rect = pygame.Rect(avuc_x - 36, avuc_y - 24, 68, 46)
        pygame.draw.ellipse(ekran, ten_ana, avuc_rect)
        pygame.draw.ellipse(ekran, (36, 32, 30), avuc_rect, 2)

        # Dört parmak (işaret, orta, yüzük, serçe)
        parmak_ofsetleri = [(-22, -36, 11), (-6, -40, 12), (10, -37, 11), (24, -31, 9)]
        for px_o, py_o, kalınlik in parmak_ofsetleri:
            pygame.draw.line(ekran, ten_ana, (avuc_x + px_o, avuc_y - 12), (avuc_x + px_o + 4, avuc_y + py_o), kalınlik)
            pygame.draw.circle(ekran, ten_isik, (avuc_x + px_o + 4, avuc_y + py_o), max(4, kalınlik // 2))

        # Başparmak
        pygame.draw.line(ekran, ten_isik, (avuc_x - 28, avuc_y - 4), (avuc_x - 52, avuc_y - 22), 12)
        pygame.draw.circle(ekran, ten_ana, (avuc_x - 52, avuc_y - 22), 6)

        # Elde tutulan çelik parça
        p_renk = sicaklik_rengi(parca_T)
        kart = pygame.Rect(avuc_x - 132, avuc_y - 98, 168, 56)
        pygame.draw.rect(ekran, (26, 30, 36), kart, border_radius=8)
        pygame.draw.rect(ekran, p_renk, kart, 3, border_radius=8)

        if sekil_idx == 1:
            pygame.draw.rect(ekran, p_renk, (kart.x + 12, kart.y + 20, 62, 14), border_radius=4)
        elif sekil_idx == 2:
            pygame.draw.circle(ekran, p_renk, (kart.x + 40, kart.y + 27), 14, 4)
        elif sekil_idx == 5:
            pygame.draw.circle(ekran, p_renk, (kart.x + 40, kart.y + 27), 13, 5)
        else:
            pygame.draw.rect(ekran, p_renk, (kart.x + 16, kart.y + 15, 48, 24), border_radius=3)

        t_ad = font_kucuk.render(f"{CELIKLER[celik_idx][0]} — {SEKILLER[sekil_idx]}", True, (245, 248, 250))
        t_is = font_kucuk.render(f"{parca_T:.0f} °C  ([E] Bırak)", True, (240, 212, 118))
        ekran.blit(t_ad, (kart.x + 8, kart.y + 3))
        ekran.blit(t_is, (kart.x + 76, kart.y + 20))

    def karakter_ciz(frame):
        if not tps_modu and not alt_basili_mi():
            return
        (cwx, cwy, _), _, _, _ = frame
        mes = math.hypot(px - cwx, py - cwy)

        fx, fy = math.cos(yaw), math.sin(yaw)
        rx, ry = math.sin(yaw), -math.cos(yaw)

        to_cam_x = cwx - px
        to_cam_y = cwy - py
        on_tarafa_bakiliyor = (to_cam_x * fx + to_cam_y * fy) > 0.08

        def w_nokta(ileri_o, sag_o, z_o):
            return (px + fx * ileri_o + rx * sag_o, py + fy * ileri_o + ry * sag_o, pz + z_o)

        def organik_govde(ileri_o, sag_o, z0, z1, r_ileri, r_sag, renk_ust, renk_yan, seg=18):
            alt = [
                w_nokta(
                    ileri_o + math.cos(2 * math.pi * k / seg) * r_ileri,
                    sag_o + math.sin(2 * math.pi * k / seg) * r_sag,
                    z0,
                )
                for k in range(seg)
            ]
            ust = [
                w_nokta(
                    ileri_o + math.cos(2 * math.pi * k / seg) * r_ileri,
                    sag_o + math.sin(2 * math.pi * k / seg) * r_sag,
                    z1,
                )
                for k in range(seg)
            ]
            y_col = golgele(renk_yan, mes)
            u_col = golgele(renk_ust, mes)

            yan_yuzler = []
            for k in range(seg):
                nk = (k + 1) % seg
                mx = (alt[k][0] + alt[nk][0] + ust[nk][0] + ust[k][0]) * 0.25
                my = (alt[k][1] + alt[nk][1] + ust[nk][1] + ust[k][1]) * 0.25
                mz = (alt[k][2] + alt[nk][2] + ust[nk][2] + ust[k][2]) * 0.25
                c_y = dunyadan_kameraya(mx, my, mz, frame)
                yan_yuzler.append((c_y[1], [alt[k], alt[nk], ust[nk], ust[k]]))

            for _, pts_y in sorted(yan_yuzler, key=lambda item: item[0], reverse=True):
                kirpilmis_cokgen_ciz(pts_y, y_col, frame, (24, 28, 34), 1)
            kirpilmis_cokgen_ciz(ust, u_col, frame, (140, 148, 158), 1)

        egil_z = egilme_oran * 0.34
        darbe_z = darbe_etkisi * 0.05
        salinim = math.sin(yurume_faz) * 0.14

        is_kiyafeti_giyili = "kiyafet" in giyili_isg or "tulum" in giyili_isg
        baret_giyili = "baret" in giyili_isg
        gozluk_giyili = "gozluk" in giyili_isg
        ayakkabi_giyili = "ayakkabi" in giyili_isg
        eldiven_giyili = "eldiven" in giyili_isg

        pantolon_ust = (42, 47, 55) if not is_kiyafeti_giyili else (52, 76, 108)
        pantolon_yan = (30, 34, 40) if not is_kiyafeti_giyili else (38, 58, 84)
        ust_gomlek_ust = (48, 72, 104) if not is_kiyafeti_giyili else (62, 96, 138)
        ust_gomlek_yan = (34, 54, 78) if not is_kiyafeti_giyili else (46, 74, 108)
        iclik_ust = (186, 190, 198)
        iclik_yan = (150, 154, 162)
        ten_ust = (176, 128, 96)
        ten_yan = (138, 98, 72)
        sac_ust = (28, 24, 22)
        sac_yan = (20, 17, 16)
        ayakkabi_ust = (148, 114, 56) if not ayakkabi_giyili else (46, 50, 56)
        ayakkabi_yan = (108, 82, 38) if not ayakkabi_giyili else (32, 35, 40)
        el_ust = (222, 166, 50) if eldiven_giyili else ten_ust
        el_yan = (176, 128, 36) if eldiven_giyili else ten_yan

        diz_z = 0.45 - egil_z * 0.25
        kalca_z = 0.88 - egil_z * 0.45 - darbe_z * 0.5
        for idx_b, sag_m in enumerate((-0.11, 0.11)):
            adim_o = salinim if idx_b == 0 else -salinim
            bot_z1 = 0.11
            organik_govde(0.03 + adim_o, sag_m, 0.0, bot_z1, 0.105, 0.072, ayakkabi_ust, ayakkabi_yan, 14)
            organik_govde(adim_o * 0.5, sag_m, bot_z1, diz_z, 0.072, 0.072, pantolon_ust, pantolon_yan, 14)
            organik_govde(adim_o * 0.35, sag_m, diz_z, kalca_z, 0.088, 0.088, pantolon_ust, pantolon_yan, 14)

        bel_z = kalca_z
        g_ust = 1.44 - egil_z - darbe_z
        organik_govde(-0.005, 0.0, bel_z - 0.04, bel_z + 0.06, 0.125, 0.185, iclik_ust, iclik_yan, 18)
        organik_govde(0.0, 0.0, bel_z + 0.04, bel_z + 0.28, 0.125, 0.185, ust_gomlek_ust, ust_gomlek_yan, 18)
        organik_govde(0.01, 0.0, bel_z + 0.26, g_ust, 0.135, 0.235, ust_gomlek_ust, ust_gomlek_yan, 18)

        bilek_z = g_ust - 0.42
        uzan_ileri = 0.24 if parca_konum == "elde" else (0.08 if darbe_etkisi > 0.05 else 0.0)
        for idx_k, sag_m in enumerate((-0.275, 0.275)):
            kol_adim = (-salinim * 0.75) if idx_k == 0 else (salinim * 0.75)
            organik_govde(kol_adim * 0.4, sag_m, g_ust - 0.16, g_ust - 0.02, 0.068, 0.068, ust_gomlek_ust, ust_gomlek_yan, 14)
            organik_govde(kol_adim * 0.75 + uzan_ileri * 0.65, sag_m * 0.96, bilek_z, g_ust - 0.15, 0.056, 0.056, iclik_ust, iclik_yan, 14)
            organik_govde(kol_adim * 0.8 + uzan_ileri, sag_m * 0.95, bilek_z - 0.10, bilek_z, 0.050, 0.050, el_ust, el_yan, 12)

        if parca_konum == "elde":
            celik_parca_ciz(
                px + fx * 0.36, py + fy * 0.36, bilek_z - 0.05,
                parca_T, SEKILLER[sekil_idx], frame, olcek=0.75
            )

        boyun_alt = g_ust
        boyun_ust = g_ust + 0.085
        organik_govde(0.005, 0.0, boyun_alt, boyun_ust, 0.068, 0.068, ten_ust, ten_yan, 14)

        k_alt = boyun_ust
        k_ust = k_alt + 0.245
        organik_govde(0.01, 0.0, k_alt, k_ust, 0.104, 0.098, ten_ust, ten_yan, 18)

        organik_govde(0.002, 0.0, k_ust - 0.085, k_ust + 0.035, 0.110, 0.104, sac_ust, sac_yan, 18)
        kirpilmis_cokgen_ciz(
            [w_nokta(-0.096, -0.082, k_alt + 0.03), w_nokta(-0.096, 0.082, k_alt + 0.03),
             w_nokta(-0.108, 0.092, k_ust - 0.03), w_nokta(-0.108, -0.092, k_ust - 0.03)],
            sac_yan, frame, (14, 12, 11), 1
        )

        for k_s in (-0.102, 0.102):
            organik_govde(0.005, k_s, k_alt + 0.075, k_alt + 0.16, 0.022, 0.015, ten_ust, ten_yan, 8)

        if on_tarafa_bakiliyor:
            for goz_s in (-0.040, 0.040):
                kirpilmis_cokgen_ciz(
                    [w_nokta(0.112, goz_s - 0.016, k_alt + 0.132), w_nokta(0.112, goz_s + 0.016, k_alt + 0.132),
                     w_nokta(0.112, goz_s + 0.016, k_alt + 0.155), w_nokta(0.112, goz_s - 0.016, k_alt + 0.155)],
                    (238, 242, 246), frame, (36, 40, 48), 1
                )
                kirpilmis_cokgen_ciz(
                    [w_nokta(0.115, goz_s - 0.007, k_alt + 0.137), w_nokta(0.115, goz_s + 0.007, k_alt + 0.137),
                     w_nokta(0.115, goz_s + 0.007, k_alt + 0.151), w_nokta(0.115, goz_s - 0.007, k_alt + 0.151)],
                    (32, 38, 46), frame, None, 0
                )
            organik_govde(0.116, 0.0, k_alt + 0.092, k_alt + 0.136, 0.022, 0.016, ten_ust, ten_yan, 8)
            kirpilmis_cokgen_ciz(
                [w_nokta(0.112, -0.024, k_alt + 0.052), w_nokta(0.112, 0.024, k_alt + 0.052),
                 w_nokta(0.112, 0.024, k_alt + 0.066), w_nokta(0.112, -0.024, k_alt + 0.066)],
                (148, 74, 74), frame, (108, 50, 50), 1
            )
            if gozluk_giyili:
                for g_s in (-0.042, 0.042):
                    kirpilmis_cokgen_ciz(
                        [w_nokta(0.125, g_s - 0.030, k_alt + 0.124), w_nokta(0.125, g_s + 0.030, k_alt + 0.124),
                         w_nokta(0.125, g_s + 0.030, k_alt + 0.166), w_nokta(0.125, g_s - 0.030, k_alt + 0.166)],
                        (134, 212, 242), frame, (220, 236, 244), 2
                    )

        if baret_giyili:
            organik_govde(0.012, 0.0, k_ust - 0.01, k_ust + 0.072, 0.124, 0.116, (236, 188, 52), (190, 146, 30), 16)

    def isg_nesnesi_ciz(isg, frame):
        wx = ODA_X_MIN + 0.08
        cy_w = isg["y"]
        cz_w = isg["z"]
        cwx, cwy, _ = frame[0]
        mes = math.hypot(wx - cwx, cy_w - cwy)
        giyildi = isg["id"] in giyili_isg
        col = golgele((92, 112, 98) if giyildi else isg["renk"], mes)

        kirpilmis_cokgen_ciz(
            [(ODA_X_MIN + 0.04, cy_w, cz_w + 0.24), (ODA_X_MIN + 0.12, cy_w, cz_w + 0.24),
             (ODA_X_MIN + 0.12, cy_w, cz_w + 0.19), (ODA_X_MIN + 0.04, cy_w, cz_w + 0.19)],
            (200, 206, 214), frame, None, 0
        )

        iid = isg["id"]
        if iid == "baret":
            kirpilmis_cokgen_ciz(
                [(wx, cy_w - 0.16, cz_w - 0.03), (wx, cy_w + 0.16, cz_w - 0.03),
                 (wx, cy_w + 0.13, cz_w + 0.09), (wx, cy_w - 0.13, cz_w + 0.09)],
                col, frame, (235, 240, 246), 2
            )
            kirpilmis_cokgen_ciz(
                [(wx, cy_w - 0.19, cz_w - 0.04), (wx, cy_w + 0.19, cz_w - 0.04),
                 (wx, cy_w + 0.19, cz_w - 0.01), (wx, cy_w - 0.19, cz_w - 0.01)],
                golgele(col, 1.4), frame, (235, 240, 246), 1
            )
        elif iid == "tulum":
            kirpilmis_cokgen_ciz(
                [(wx, cy_w - 0.13, cz_w - 0.06), (wx, cy_w + 0.13, cz_w - 0.06),
                 (wx, cy_w + 0.15, cz_w + 0.14), (wx, cy_w - 0.15, cz_w + 0.14)],
                col, frame, (220, 232, 244), 2
            )
            for b_o in (-0.08, 0.08):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w + b_o - 0.05, cz_w - 0.34), (wx, cy_w + b_o + 0.05, cz_w - 0.34),
                     (wx, cy_w + b_o + 0.05, cz_w - 0.06), (wx, cy_w + b_o - 0.05, cz_w - 0.06)],
                    col, frame, (220, 232, 244), 2
                )
        elif iid == "yelek":
            kirpilmis_cokgen_ciz(
                [(wx, cy_w - 0.14, cz_w - 0.18), (wx, cy_w + 0.14, cz_w - 0.18),
                 (wx, cy_w + 0.16, cz_w + 0.12), (wx, cy_w - 0.16, cz_w + 0.12)],
                col, frame, (238, 232, 200), 2
            )
            for r_z in (cz_w - 0.08, cz_w + 0.03):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w - 0.14, r_z - 0.02), (wx, cy_w + 0.14, r_z - 0.02),
                     (wx, cy_w + 0.14, r_z + 0.02), (wx, cy_w - 0.14, r_z + 0.02)],
                    (220, 226, 234), frame, None, 0
                )
        elif iid == "gozluk":
            for oy in (-0.09, 0.09):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w + oy - 0.075, cz_w - 0.045), (wx, cy_w + oy + 0.075, cz_w - 0.045),
                     (wx, cy_w + oy + 0.075, cz_w + 0.055), (wx, cy_w + oy - 0.075, cz_w + 0.055)],
                    col, frame, (235, 242, 248), 2
                )
        elif iid == "maske":
            kirpilmis_cokgen_ciz(
                [(wx, cy_w - 0.10, cz_w - 0.08), (wx, cy_w + 0.10, cz_w - 0.08),
                 (wx, cy_w + 0.12, cz_w + 0.06), (wx, cy_w - 0.12, cz_w + 0.06)],
                col, frame, (220, 232, 244), 2
            )
            for f_o in (-0.14, 0.14):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w + f_o - 0.045, cz_w - 0.05), (wx, cy_w + f_o + 0.045, cz_w - 0.05),
                     (wx, cy_w + f_o + 0.045, cz_w + 0.05), (wx, cy_w + f_o - 0.045, cz_w + 0.05)],
                    (62, 74, 88), frame, (210, 222, 234), 1
                )
        elif iid == "eldiven":
            for p_o in (-0.07, 0.07):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w + p_o - 0.05, cz_w - 0.14), (wx, cy_w + p_o + 0.05, cz_w - 0.14),
                     (wx, cy_w + p_o + 0.055, cz_w + 0.05), (wx, cy_w + p_o - 0.055, cz_w + 0.05)],
                    col, frame, (236, 224, 228), 2
                )
        else:
            for a_o in (-0.09, 0.09):
                kirpilmis_cokgen_ciz(
                    [(wx, cy_w + a_o - 0.06, cz_w - 0.12), (wx, cy_w + a_o + 0.06, cz_w - 0.12),
                     (wx, cy_w + a_o + 0.11, cz_w - 0.02), (wx, cy_w + a_o - 0.06, cz_w + 0.08)],
                    col, frame, (220, 228, 236), 2
                )

        p_etiket = kamera_noktasi(*dunyadan_kameraya(ODA_X_MIN + 0.12, cy_w, cz_w + 0.30, frame))
        if p_etiket and mes < 15.0:
            durum_yazi = f"{isg['ad']} [GİYİLİ]" if giyildi else f"{isg['ad']} ([B] Giy)"
            t_item = font_kucuk.render(durum_yazi, True, (138, 224, 156) if giyildi else (242, 214, 128))
            ekran.blit(t_item, (int(p_etiket[0]) - t_item.get_width() // 2, int(p_etiket[1]) - t_item.get_height() // 2))

    def firin_efekt_ciz(x, y, w, d, h, baca_z, mesafe, frame, aktif):
        ates_renk = (232, 102, 28) if aktif else (136, 56, 24)
        kirpilmis_cokgen_ciz(
            [(x - w * 0.26, y - d * 0.515, 0.52), (x + w * 0.26, y - d * 0.515, 0.52),
             (x + w * 0.26, y - d * 0.515, 0.98), (x - w * 0.26, y - d * 0.515, 0.98)],
            golgele(ates_renk, mesafe), frame, (240, 165, 65), 1
        )
        for i in range(4):
            faz = (zaman_sayaci * 0.65 + i * 0.25) % 1.0
            dz = baca_z + 0.12 + faz * 0.85
            dx = x + w * 0.25 + math.sin(zaman_sayaci * 2.0 + i) * 0.08 * faz
            dy = y + faz * 0.12
            r_duman = 0.11 + faz * 0.18
            duman_renk = golgele((158, 164, 172), mesafe)
            silindir_ciz(dx, dy, dz, dz + 0.09, r_duman, duman_renk, duman_renk, mesafe, frame)

    def ekipman_ciz_3d(eq, frame):
        w, d, h = eq["w"], eq["d"], eq["h"]
        x, y = eq["x"], eq["y"]
        tip = eq["tip"]
        cwx, cwy, _ = frame[0]
        mesafe = math.hypot(x - cwx, y - cwy)

        if tip == "masa":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h - 0.08, 0.08, 0.08, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            # Alt etek ve dolu tezgâh tablası
            parca_kutu_ciz(x, y, h - 0.16, h - 0.08, w * 0.94, d * 0.90, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, TEZGAH_UST, ANTRASIT, mesafe, frame)
            kirpilmis_cokgen_ciz(
                [(x - w * 0.28, y - d * 0.18, h + 0.002), (x + w * 0.12, y - d * 0.22, h + 0.002),
                 (x + w * 0.22, y + d * 0.16, h + 0.002), (x - w * 0.18, y + d * 0.20, h + 0.002)],
                (34, 38, 44), frame, None, 0
            )
            tabla_z = h
        elif tip == "firin":
            parca_kutu_ciz(x, y, 0.0, 0.35, w * 0.94, d * 0.94, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, 0.35, h, w, d, (124, 72, 48), (88, 48, 32), mesafe, frame)
            parca_kutu_ciz(x, y, h, h + 0.08, w * 1.04, d * 1.04, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            baca_z = h + 0.42
            parca_kutu_ciz(x + w * 0.25, y, h + 0.08, baca_z, 0.22, 0.22, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            firin_efekt_ciz(x, y, w, d, h, baca_z, mesafe, frame, parca_konum == "firin")
            tabla_z = baca_z + 0.35
        elif tip == "bekleme":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h - 0.08, 0.08, 0.08, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, h - 0.16, h - 0.08, w * 0.94, d * 0.90, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, TEZGAH_UST, ANTRASIT, mesafe, frame)
            kirpilmis_cokgen_ciz(
                [(x - w * 0.22, y - d * 0.14, h + 0.002), (x + w * 0.18, y - d * 0.16, h + 0.002),
                 (x + w * 0.14, y + d * 0.18, h + 0.002), (x - w * 0.24, y + d * 0.12, h + 0.002)],
                (34, 38, 44), frame, None, 0
            )
            tabla_z = h
        elif tip == "sekil":
            # Dolu şekil verme tezgâhı ve örs bloğu
            parca_kutu_ciz(x, y, 0.0, 0.68, w * 0.92, d * 0.90, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, 0.68, 0.80, w, d, TEZGAH_UST, ANTRASIT, mesafe, frame)
            parca_kutu_ciz(x, y, 0.80, h, w * 0.62, d * 0.62, (112, 118, 128), (72, 78, 86), mesafe, frame)
            tabla_z = h
        elif tip == "raf":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h + 0.65, 0.08, 0.08, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, 0.35, 0.42, w, d, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y, h - 0.07, h, w, d, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            tabla_z = h + 0.65
        else:
            # Soğutma havuzu: dış duvarlar + içini dolduran sıvı/banyo kütlesi
            dk = 0.08
            parca_kutu_ciz(x, y, 0.0, 0.10, w, d, ANTRASIT, ANTRASIT_KOYU, mesafe, frame)
            # İçini dolduran sıvı hacmi
            sivi_ust = golgele((min(255, eq["renk"][0] + 24), min(255, eq["renk"][1] + 24), min(255, eq["renk"][2] + 24)), mesafe)
            sivi_yan = golgele(eq["renk"], mesafe)
            parca_kutu_ciz(x, y, 0.10, h - 0.05, w - dk * 2, d - dk * 2, sivi_ust, sivi_yan, mesafe, frame)
            # Havuz kenar duvarları
            parca_kutu_ciz(x, y - d * 0.5 + dk * 0.5, 0.10, h, w, dk, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x, y + d * 0.5 - dk * 0.5, 0.10, h, w, dk, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x - w * 0.5 + dk * 0.5, y, 0.10, h, dk, d - dk * 2, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            parca_kutu_ciz(x + w * 0.5 - dk * 0.5, y, 0.10, h, dk, d - dk * 2, TEZGAH_UST, ANTRASIT_KOYU, mesafe, frame)
            tabla_z = h

        if eq["id"] == "tezgah" and parca_konum == "tezgah":
            celik_parca_ciz(x, y, h, parca_T, SEKILLER[sekil_idx], frame)

        parca_burada = (
            (eq["id"] == "firin" and parca_konum == "firin")
            or (eq["id"] == "bekleme" and parca_konum == "bekleme")
            or (eq["id"] == "sekil" and parca_konum == "sekil")
            or (eq["ortam_idx"] == ortam_idx and parca_konum == "tank")
        )
        if parca_burada:
            z_k = 0.62 if eq["id"] == "firin" else (h - 0.03 if tip == "tank" else h)
            celik_parca_ciz(x, y, z_k, parca_T, SEKILLER[sekil_idx], frame)

        if eq["id"] == "raf" and raftaki_parcalar:
            for idx_r, rp in enumerate(raftaki_parcalar[-6:]):
                of_x = -0.45 + (idx_r % 3) * 0.45
                of_y = -0.15 + (idx_r // 3) * 0.30
                celik_parca_ciz(x + of_x, y + of_y, h, rp["T"], rp["sekil"], frame, olcek=0.65)

        c_pt = dunyadan_kameraya(x, y, tabla_z + 0.25, frame)
        pr = kamera_noktasi(*c_pt) if c_pt else None
        if pr and mesafe < 16.0:
            sx, sy = pr
            if -140 < sx < fps_w + 140 and -40 < sy < fps_h + 40:
                yazi = font_kucuk.render(eq["ad"], True, (238, 224, 168))
                ekran.blit(yazi, (int(sx) - yazi.get_width() // 2, int(sy)))

    def dekor_nesneleri_ciz(frame):
        cwx, cwy, _ = frame[0]
        for dk in DEKOR_NESNELER:
            mesafe = math.hypot(dk["x"] - cwx, dk["y"] - cwy)
            if dk["tip"] == "silindir":
                silindir_ciz(dk["x"], dk["y"], 0.0, dk["h"], dk["w"] * 0.45, dk["renk"], ANTRASIT_KOYU, mesafe, frame)
            else:
                parca_kutu_ciz(dk["x"], dk["y"], 0.0, dk["h"], dk["w"], dk["d"], dk["renk"], ANTRASIT_KOYU, mesafe, frame)

    def gosterisli_odul_ekrani_ciz():
        karartma = pygame.Surface((fps_w, fps_h), pygame.SRCALPHA)
        karartma.fill((6, 8, 12, 180))
        ekran.blit(karartma, (0, 0))

        kart = pygame.Rect(fps_w // 2 - 340, fps_h // 2 - 155, 680, 310)
        pygame.draw.rect(ekran, (34, 28, 14), kart, border_radius=14)
        pygame.draw.rect(ekran, (255, 212, 74), kart, 4, border_radius=14)

        ic_cerceve = kart.inflate(-18, -18)
        pygame.draw.rect(ekran, (196, 152, 42), ic_cerceve, 2, border_radius=10)

        t1 = font_odul_alt.render("★ TÜM GÖREVLER BAŞARIYLA TAMAMLANDI ★", True, (255, 224, 110))
        t2 = font_odul_baslik.render("KAZANDIĞIN ÖDÜL: ÇİFT MAAŞ", True, (255, 248, 205))
        t3 = font_normal.render(f"Toplam Puan: {puan}  |  Kapatmak için [Esc], [Enter] veya [Space] bas", True, (220, 232, 224))

        ekran.blit(t1, (kart.centerx - t1.get_width() // 2, kart.y + 42))
        ekran.blit(t2, (kart.centerx - t2.get_width() // 2, kart.y + 115))
        ekran.blit(t3, (kart.centerx - t3.get_width() // 2, kart.y + 225))

    def crosshair_hedefi(frame):
        (cwx, cwy, cwz), (fx, fy, fz), _, _ = frame
        en_iyi = None
        en_iyi_aci = 0.16
        for eq in EKIPMANLAR:
            vx = eq["x"] - cwx
            vy = eq["y"] - cwy
            vz = (eq["h"] * 0.65) - cwz
            mes = math.sqrt(vx * vx + vy * vy + vz * vz)
            if mes < 0.2 or mes > 15.0:
                continue
            dot = (vx * fx + vy * fy + vz * fz) / mes
            dot = max(-1.0, min(1.0, dot))
            aci = math.acos(dot)
            if aci < en_iyi_aci:
                en_iyi_aci = aci
                en_iyi = (eq, mes)
        return en_iyi

    def duvar_ve_cati_ciz(frame):
        cwx, cwy, _ = frame[0]
        paneller = [
            (math.hypot(0.0 - cwx, 0.0 - cwy) + 5.0,
             [(ODA_X_MIN, ODA_Y_MIN, DUVAR_Z), (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z),
              (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z)],
             GRI_CATI, (86, 92, 100), 1),
            (math.hypot(0.0 - cwx, ODA_Y_MAX - cwy),
             [(ODA_X_MIN, ODA_Y_MAX, 0.0), (ODA_X_MAX, ODA_Y_MAX, 0.0),
              (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(ODA_X_MIN - cwx, 0.0 - cwy),
             [(ODA_X_MIN, ODA_Y_MIN, 0.0), (ODA_X_MIN, ODA_Y_MAX, 0.0),
              (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MIN, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(ODA_X_MAX - cwx, 0.0 - cwy),
             [(ODA_X_MAX, ODA_Y_MAX, 0.0), (ODA_X_MAX, ODA_Y_MIN, 0.0),
              (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z), (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
        ]

        kapi_yari = 1.05
        paneller.extend([
            (math.hypot(-4.5 - cwx, ODA_Y_MIN - cwy),
             [(ODA_X_MIN, ODA_Y_MIN, 0.0), (-kapi_yari, ODA_Y_MIN, 0.0),
              (-kapi_yari, ODA_Y_MIN, DUVAR_Z), (ODA_X_MIN, ODA_Y_MIN, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(4.5 - cwx, ODA_Y_MIN - cwy),
             [(kapi_yari, ODA_Y_MIN, 0.0), (ODA_X_MAX, ODA_Y_MIN, 0.0),
              (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z), (kapi_yari, ODA_Y_MIN, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(0.0 - cwx, ODA_Y_MIN - cwy),
             [(-kapi_yari, ODA_Y_MIN, 2.15), (kapi_yari, ODA_Y_MIN, 2.15),
              (kapi_yari, ODA_Y_MIN, DUVAR_Z), (-kapi_yari, ODA_Y_MIN, DUVAR_Z)],
             GRI_DUVAR, (104, 110, 118), 1),
        ])

        if not kapi_acik:
            paneller.append((
                math.hypot(0.0 - cwx, ODA_Y_MIN + 0.03 - cwy),
                [(-kapi_yari, ODA_Y_MIN + 0.03, 0.0), (kapi_yari, ODA_Y_MIN + 0.03, 0.0),
                 (kapi_yari, ODA_Y_MIN + 0.03, 2.15), (-kapi_yari, ODA_Y_MIN + 0.03, 2.15)],
                ANTRASIT, (196, 158, 62), 2
            ))
        else:
            paneller.append((
                math.hypot(-kapi_yari - cwx, ODA_Y_MIN + 1.0 - cwy),
                [(-kapi_yari, ODA_Y_MIN + 0.03, 0.0), (-kapi_yari, ODA_Y_MIN + 2.05, 0.0),
                 (-kapi_yari, ODA_Y_MIN + 2.05, 2.15), (-kapi_yari, ODA_Y_MIN + 0.03, 2.15)],
                (54, 62, 70), (112, 184, 130), 2
            ))

        paneller.extend([
            (math.hypot(ODA_X_MAX - 0.04 - cwx, 0.0 - cwy),
             [(ODA_X_MAX - 0.04, 2.4, 1.30), (ODA_X_MAX - 0.04, -2.4, 1.30),
              (ODA_X_MAX - 0.04, -2.4, 2.25), (ODA_X_MAX - 0.04, 2.4, 2.25)],
             ANTRASIT_KOYU, (196, 158, 64), 2),
            (math.hypot(ODA_X_MIN + 0.04 - cwx, 0.0 - cwy),
             [(ODA_X_MIN + 0.04, -4.4, 1.10), (ODA_X_MIN + 0.04, 4.4, 1.10),
              (ODA_X_MIN + 0.04, 4.4, 2.35), (ODA_X_MIN + 0.04, -4.4, 2.35)],
             ANTRASIT_KOYU, (186, 144, 46), 2),
            (math.hypot(0.0 - cwx, ODA_Y_MAX - 0.04 - cwy),
             [(-3.2, ODA_Y_MAX - 0.04, 1.15), (3.2, ODA_Y_MAX - 0.04, 1.15),
              (3.2, ODA_Y_MAX - 0.04, 2.52), (-3.2, ODA_Y_MAX - 0.04, 2.52)],
             (24, 28, 34), (242, 198, 72), 3),
        ])

        for _, pts, col, k_col, kal in sorted(paneller, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts, col, frame, k_col, kal)

        for isg in ISG_URUNLERI:
            isg_nesnesi_ciz(isg, frame)

        yuzey_metni_3d_ciz(
            "YILMAZ STEEL",
            (-2.65, ODA_Y_MAX - 0.06, 1.74),
            (2.65, ODA_Y_MAX - 0.06, 1.74),
            (2.65, ODA_Y_MAX - 0.06, 2.40),
            (-2.65, ODA_Y_MAX - 0.06, 2.40),
            (248, 212, 92), frame
        )
        yuzey_metni_3d_ciz(
            "ISIL İŞLEM ATÖLYESİ",
            (-2.25, ODA_Y_MAX - 0.06, 1.24),
            (2.25, ODA_Y_MAX - 0.06, 1.24),
            (2.25, ODA_Y_MAX - 0.06, 1.66),
            (-2.25, ODA_Y_MAX - 0.06, 1.66),
            (212, 222, 232), frame
        )

        yuzey_metni_3d_ciz(
            "YILMAZ STEEL",
            (ODA_X_MAX - 0.06, 2.05, 1.45),
            (ODA_X_MAX - 0.06, -2.05, 1.45),
            (ODA_X_MAX - 0.06, -2.05, 2.14),
            (ODA_X_MAX - 0.06, 2.05, 2.14),
            (238, 198, 88), frame
        )

        yuzey_metni_3d_ciz(
            "İŞ SAĞLIĞI VE GÜVENLİĞİ ([B])",
            (ODA_X_MIN + 0.06, -3.4, 2.08),
            (ODA_X_MIN + 0.06, 3.4, 2.08),
            (ODA_X_MIN + 0.06, 3.4, 2.32),
            (ODA_X_MIN + 0.06, -3.4, 2.32),
            (238, 198, 88), frame
        )

    calisiyor = True
    while calisiyor:
        dt = min(saat.tick(60) / 1000.0, 0.05)
        zaman_sayaci += dt
        darbe_etkisi = max(0.0, darbe_etkisi - dt * 4.5)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                calisiyor = False
            elif event.type == pygame.VIDEORESIZE and not tam_ekran:
                pencere_w, pencere_h = max(900, event.w), max(600, event.h)
                ekran_modunu_guncelle(False, pencere_w, pencere_h)
            elif event.type == pygame.MOUSEMOTION and fare_kilitli:
                dx, dy = event.rel
                if abs(dx) > 0 or abs(dy) > 0:
                    if alt_basili_mi():
                        inceleme_yaw -= dx * 0.0055
                        inceleme_pitch = float(np.clip(inceleme_pitch + dy * 0.0045, -0.55, 1.15))
                    else:
                        yaw -= dx * 0.0036
                        pitch = float(np.clip(pitch - dy * 0.0036, -1.25, 1.25))
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and (event.mod & pygame.KMOD_ALT):
                    ekran_modunu_guncelle(not tam_ekran)
                    mesaj = "Tam ekran açıldı [Alt+Enter]." if tam_ekran else "Pencereli moda geçildi [Alt+Enter]."
                    continue

                if odul_ekrani_acik and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    odul_ekrani_acik = False
                    mesaj = "Ödül ekranı kapatıldı; atölyeye devam edebilirsin."
                    continue

                if event.key == pygame.K_q:
                    calisiyor = False
                elif event.key == pygame.K_f:
                    tps_modu = not tps_modu
                    mesaj = "TPS (Üçüncü Şahıs) kamera aktif [F]." if tps_modu else "FPS (Birinci Şahıs) kamera aktif [F]."
                elif event.key == pygame.K_F1:
                    f1_panel_acik = not f1_panel_acik
                    mesaj = "Sağ panel AÇILDI [F1]." if f1_panel_acik else "Sağ panel KAPATILDI [F1]."
                elif event.key == pygame.K_ESCAPE:
                    fare_kilitli = not fare_kilitli
                    pygame.event.set_grab(fare_kilitli)
                    pygame.mouse.set_visible(not fare_kilitli)
                    pygame.mouse.get_rel()
                    if fare_kilitli:
                        pygame.mouse.set_pos(fps_w // 2, fps_h // 2)
                elif event.key == pygame.K_SPACE:
                    if pz <= 0.001 and abs(vz) < 0.01:
                        vz = 4.6
                        mesaj = "Karakter zıpladı! [Space]"
                elif event.key == pygame.K_p:
                    simulasyon_aktif = not simulasyon_aktif
                elif event.key == pygame.K_o:
                    kapi_acik = not kapi_acik
                    mesaj = "Giriş kapısı AÇILDI [O]." if kapi_acik else "Giriş kapısı KAPATILDI [O]."
                elif event.key == pygame.K_b:
                    isg_giy_veya_cikar()
                elif event.key == pygame.K_e:
                    etkilesim()
                elif event.key == pygame.K_g:
                    sekil_degistir_tezgah()
                elif event.key == pygame.K_r:
                    parca_konum = "tezgah"
                    parca_T = 25.0
                    sekil_idx = 0
                    isitma_gecen = 0.0
                    bekleme_gecen = 0.0
                    soguma_gecen = 0.0
                    isitma_tamam = False
                    bekleme_tamam = False
                    soguma_tamam = False
                    mesaj = "Aktif parça sıfırlandı (puan ve görevler korundu)."
                elif event.key == pygame.K_1:
                    celik_idx = (celik_idx + 1) % len(CELIKLER)
                    c_kod, c_cr, c_tur = CELIKLER[celik_idx]
                    mesaj = f"[1] Malzeme: {c_kod} ({c_cr}) — {c_tur}"
                elif event.key == pygame.K_2:
                    islem_idx = (islem_idx + 1) % len(ISLEMLER)
                    y_isl = aktif_islem()
                    mesaj = f"[2] Yapılacak İşlem: {y_isl['ad']} ({y_isl['hedef_T']} °C)"
                elif event.key == pygame.K_3:
                    ortam_idx = (ortam_idx + 1) % len(SOGUTMA_ORTAMLARI)
                    y_ort = aktif_ortam()
                    mesaj = f"[3] Soğutma İşlemi: {y_ort['ad']} — {y_ort['not']}"
                elif event.key == pygame.K_4:
                    kesit_idx = (kesit_idx + 1) % len(KESITLER)
                    mesaj = f"[4] Kesit: {aktif_kesit()[0]}"
                elif event.key == pygame.K_t:
                    zaman_idx = (zaman_idx + 1) % len(ZAMAN_OLCEKLERI)
                    mesaj = f"[T] Hız: {ZAMAN_OLCEKLERI[zaman_idx]:.0f}x"

        tuslar = pygame.key.get_pressed()

        if alt_basili_mi():
            if tuslar[pygame.K_LEFT] or tuslar[pygame.K_j]:
                inceleme_yaw += 2.6 * dt
            if tuslar[pygame.K_RIGHT] or tuslar[pygame.K_l]:
                inceleme_yaw -= 2.6 * dt
            if tuslar[pygame.K_UP]:
                inceleme_pitch = float(np.clip(inceleme_pitch + 1.8 * dt, -0.55, 1.15))
            if tuslar[pygame.K_DOWN]:
                inceleme_pitch = float(np.clip(inceleme_pitch - 1.8 * dt, -0.55, 1.15))
        else:
            if tuslar[pygame.K_LEFT] or tuslar[pygame.K_j]:
                yaw += 3.0 * dt
            if tuslar[pygame.K_RIGHT] or tuslar[pygame.K_l]:
                yaw -= 3.0 * dt
            if tuslar[pygame.K_UP]:
                pitch = float(np.clip(pitch + 2.2 * dt, -1.25, 1.25))
            if tuslar[pygame.K_DOWN]:
                pitch = float(np.clip(pitch - 2.2 * dt, -1.25, 1.25))

        egil_hedef = 1.0 if (tuslar[pygame.K_LCTRL] or tuslar[pygame.K_RCTRL]) else 0.0
        egilme_oran += (egil_hedef - egilme_oran) * min(1.0, dt * 12.0)

        if pz > 0.0 or vz > 0.0:
            pz += vz * dt
            vz -= 12.5 * dt
            if pz <= 0.0:
                pz = 0.0
                vz = 0.0

        ileri = 0.0
        yan = 0.0
        if tuslar[pygame.K_w]:
            ileri += 1.0
        if tuslar[pygame.K_s]:
            ileri -= 1.0
        if tuslar[pygame.K_d]:
            yan += 1.0
        if tuslar[pygame.K_a]:
            yan -= 1.0

        hareket_etti = False
        if ileri != 0.0 or yan != 0.0:
            hiz = (2.1 if egilme_oran > 0.5 else 3.5) * dt
            fx_y, fy_y = math.cos(yaw), math.sin(yaw)
            rx_y, ry_y = math.sin(yaw), -math.cos(yaw)
            vx = (fx_y * ileri + rx_y * yan) * hiz
            vy = (fy_y * ileri + ry_y * yan) * hiz
            if not carpisma_var_mi(px + vx, py):
                px += vx
                hareket_etti = True
            if not carpisma_var_mi(px, py + vy):
                py += vy
                hareket_etti = True

        if hareket_etti and pz <= 0.01:
            yurume_faz += dt * 11.0
            son_adim_sayaci -= dt
            if son_adim_sayaci <= 0.0:
                ses_cal("adim")
                son_adim_sayaci = 0.34 if egilme_oran <= 0.5 else 0.46
        else:
            yurume_faz = 0.0
            son_adim_sayaci = 0.05

        isl = aktif_islem()
        ort = aktif_ortam()
        z_olcek = ZAMAN_OLCEKLERI[zaman_idx]
        sim_dt = dt * z_olcek

        if parca_konum == "firin" and not isitma_tamam and simulasyon_aktif:
            firin_ses_sayac -= dt
            if firin_ses_sayac <= 0.0:
                ses_cal("firin")
                firin_ses_sayac = 3.15
        if parca_konum == "tank" and not soguma_tamam and simulasyon_aktif:
            cos_ses_sayac -= dt
            if cos_ses_sayac <= 0.0:
                ses_cal("cos")
                cos_ses_sayac = 0.90

        if simulasyon_aktif:
            if parca_konum == "firin" and not isitma_tamam:
                hedef_is = hedef_isitma_suresi()
                isitma_gecen = min(hedef_is, isitma_gecen + sim_dt)
                son_isitma_sure = round(isitma_gecen, 1)
                oran = min(1.0, isitma_gecen / max(0.5, hedef_is))
                parca_T = 25.0 + (float(isl["hedef_T"]) - 25.0) * oran
                yuzde = int(oran * 100)
                if isitma_gecen >= hedef_is:
                    isitma_tamam = True
                    parca_T = float(isl["hedef_T"])
                    mesaj = f"Isıtma süresi durdu ({isitma_gecen:.1f} sn, {isl['hedef_T']} °C). [E] ile fırından al."
                else:
                    mesaj = f"Fırın çalışıyor: {parca_T:.0f}/{isl['hedef_T']} °C (%{yuzde}, {isitma_gecen:.1f} sn)"
            elif parca_konum == "bekleme" and not bekleme_tamam:
                hedef_bk = hedef_bekleme_suresi()
                bekleme_gecen = min(hedef_bk, bekleme_gecen + sim_dt)
                oran_b = min(1.0, bekleme_gecen / max(0.5, hedef_bk))
                if bekleme_gecen >= hedef_bk:
                    bekleme_tamam = True
                    mesaj = f"Bekletme süresi durdu ({bekleme_gecen:.1f} sn). [E] ile alıp sıradaki adıma geç."
                else:
                    mesaj = f"Bekletmede homojenleşiyor: %{int(oran_b * 100)} ({bekleme_gecen:.1f} sn)"
            elif parca_konum == "tank" and not soguma_tamam:
                hedef_sg = hedef_soguma_suresi(ort)
                soguma_gecen = min(hedef_sg, soguma_gecen + sim_dt)
                oran_s = min(1.0, soguma_gecen / max(0.5, hedef_sg))
                parca_T = max(25.0, float(isl["hedef_T"]) - (float(isl["hedef_T"]) - 25.0) * oran_s)
                if soguma_gecen >= hedef_sg:
                    soguma_tamam = True
                    parca_T = 25.0
                    degerlendir(ort)
                else:
                    mesaj = f"COSSS {ort['ad']} soğuyor: {parca_T:.0f} °C ({soguma_gecen:.1f} sn)"

        frame = kamera_frame()
        (cwx, cwy, cwz), (fx, fy, fz), _, _ = frame

        ekran.fill((22, 25, 29))
        ufuk_y = int(np.clip(fps_h * 0.5 + (fz / max(0.15, math.hypot(fx, fy))) * odak, 0, fps_h))
        pygame.draw.rect(ekran, (38, 41, 46), (0, ufuk_y, fps_w, fps_h - ufuk_y))

        for lx_w, ly_w, l_yaricap, l_renk in KIR_LEKELERI:
            leke_pts = []
            for k in range(8):
                aci = (2.0 * math.pi * k) / 8.0
                r_k = l_yaricap * (0.78 + 0.25 * math.sin(k * 2.1 + lx_w))
                leke_pts.append((lx_w + math.cos(aci) * r_k, ly_w + math.sin(aci) * r_k, 0.002))
            kirpilmis_cokgen_ciz(leke_pts, l_renk, frame, None, 0)

        for gx in range(-8, 9):
            c1 = dunyadan_kameraya(float(gx), float(ODA_Y_MIN), 0.0, frame)
            c2 = dunyadan_kameraya(float(gx), float(ODA_Y_MAX), 0.0, frame)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 56, 62), p1, p2, 1)
        for gy in range(-7, 8):
            c1 = dunyadan_kameraya(float(ODA_X_MIN), float(gy), 0.0, frame)
            c2 = dunyadan_kameraya(float(ODA_X_MAX), float(gy), 0.0, frame)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 56, 62), p1, p2, 1)

        duvar_ve_cati_ciz(frame)
        dekor_nesneleri_ciz(frame)

        for eq in sorted(EKIPMANLAR, key=lambda e: math.hypot(e["x"] - cwx, e["y"] - cwy), reverse=True):
            ekipman_ciz_3d(eq, frame)

        karakter_ciz(frame)
        fps_eldeki_parca_ciz()

        cx, cy = fps_w // 2, fps_h // 2

        hedef = crosshair_hedefi(frame)
        ch_renk = (128, 204, 148) if hedef else (226, 186, 76)
        pygame.draw.line(ekran, ch_renk, (cx - 12, cy), (cx + 12, cy), 2)
        pygame.draw.line(ekran, ch_renk, (cx, cy - 12), (cx, cy + 12), 2)

        if hedef:
            h_eq, h_mes = hedef
            h_rect = pygame.Rect(cx - 240, cy + 20, 480, 52)
            panel_ciz(ekran, h_rect, 224, (128, 204, 148))
            ekran.blit(font_normal.render(f"+ Hedef: {h_eq['ad']} ({h_mes:.1f} m)", True, (238, 216, 134)), (cx - 224, cy + 25))
            ekran.blit(font_kucuk.render(h_eq["aciklama"], True, (214, 220, 226)), (cx - 224, cy + 48))

        c_kod, c_cr, c_tur = CELIKLER[celik_idx]
        yon_metni, yon_aci = yon_adi(yaw)
        kapi_durum = "AÇIK" if kapi_acik else "KAPALI"
        kam_mod = "360° İNCELEME [ALT]" if alt_basili_mi() else ("TPS" if tps_modu else "FPS")

        ust_rect = pygame.Rect(14, 12, fps_w - 28, 92)
        panel_ciz(ekran, ust_rect, 232, (115, 124, 134))

        puan_kutu = pygame.Rect(fps_w - 208, 20, 182, 76)
        pygame.draw.rect(ekran, (48, 38, 16), puan_kutu, border_radius=8)
        pygame.draw.rect(ekran, (250, 204, 72), puan_kutu, 2, border_radius=8)
        ekran.blit(font_kucuk.render("OYUN PUANI", True, (250, 204, 72)), (puan_kutu.x + 12, puan_kutu.y + 6))
        ekran.blit(font_puan.render(f"{puan} PUAN", True, (255, 240, 165)), (puan_kutu.x + 12, puan_kutu.y + 26))
        ekran.blit(font_kucuk.render(f"Kesit [4]: {aktif_kesit()[0]}", True, (186, 214, 194)), (puan_kutu.x + 12, puan_kutu.y + 54))

        kullanilabilir_w = max(540, puan_kutu.left - 38)
        kart_alan_w = kullanilabilir_w // 3
        kart_y = 18
        kart_h = 52

        k1_rect = pygame.Rect(24, kart_y, kart_alan_w - 10, kart_h)
        k2_rect = pygame.Rect(24 + kart_alan_w, kart_y, kart_alan_w - 10, kart_h)
        k3_rect = pygame.Rect(24 + kart_alan_w * 2, kart_y, kart_alan_w - 10, kart_h)

        pygame.draw.rect(ekran, (30, 36, 44), k1_rect, border_radius=6)
        pygame.draw.rect(ekran, (232, 194, 96), k1_rect, 2, border_radius=6)
        ekran.blit(font_kucuk.render("MALZEME [1]", True, (232, 194, 96)), (k1_rect.x + 10, k1_rect.y + 5))
        ekran.blit(font_baslik.render(f"{c_kod} ({c_cr})", True, (242, 246, 250)), (k1_rect.x + 10, k1_rect.y + 24))

        pygame.draw.rect(ekran, (44, 32, 28), k2_rect, border_radius=6)
        pygame.draw.rect(ekran, (236, 134, 86), k2_rect, 2, border_radius=6)
        ekran.blit(font_kucuk.render("YAPILACAK İŞLEM [2]", True, (245, 162, 118)), (k2_rect.x + 10, k2_rect.y + 5))
        ekran.blit(font_baslik.render(f"{isl['ad']} — {isl['hedef_T']} °C", True, (255, 240, 232)), (k2_rect.x + 10, k2_rect.y + 24))

        pygame.draw.rect(ekran, (26, 40, 48), k3_rect, border_radius=6)
        pygame.draw.rect(ekran, (118, 198, 224), k3_rect, 2, border_radius=6)
        ekran.blit(font_kucuk.render("SOĞUTMA İŞLEMİ [3]", True, (138, 212, 236)), (k3_rect.x + 10, k3_rect.y + 5))
        ekran.blit(font_baslik.render(f"{ort['ad']}", True, (234, 248, 255)), (k3_rect.x + 10, k3_rect.y + 24))

        ekran.blit(
            font_normal.render(
                f"Durum: {mesaj}  |  Kamera: {kam_mod}  |  Kapı [O]: {kapi_durum}  |  {yon_metni} {yon_aci}°",
                True, (226, 232, 238),
            ),
            (26, 77),
        )

        sag_w = 485
        sag_h = fps_h - 170
        sag_rect = pygame.Rect(fps_w - sag_w - 14, 112, sag_w, sag_h)

        if f1_panel_acik:
            panel_ciz(ekran, sag_rect, 232, (115, 124, 134))
            sx0 = sag_rect.x + 14
            ry = sag_rect.y + 10

            muh_etiket, muh_renk, _ = muhendislik_durumu()
            ekran.blit(font_f1_baslik.render(f"MÜHENDİSLİK: {muh_etiket}  ([F1])", True, muh_renk), (sx0, ry))
            ry += 22
            ekran.blit(font_f1_normal.render(f"Malzeme: {c_kod} | {c_cr}", True, (238, 216, 134)), (sx0, ry))
            ry += 19
            ekran.blit(font_f1_kucuk.render(f"Tür: {c_tur[:56]}", True, (176, 214, 186)), (sx0, ry))
            ry += 18
            ekran.blit(font_f1_kucuk.render(f"Mikroyapı: {isl['mikroyapi']}", True, (168, 214, 178)), (sx0, ry))
            ry += 20

            pygame.draw.line(ekran, (72, 78, 86), (sx0, ry), (sag_rect.right - 14, ry), 1)
            ry += 7
            ekran.blit(font_f1_baslik.render("YAPMAMIZ GEREKEN ADIMLAR & GÖREVLER", True, (250, 204, 72)), (sx0, ry))
            ry += 20
            akt_adim = aktif_asama_indeksi()
            for idx_a, adim_metin in enumerate(isl["asamalar"]):
                if idx_a < akt_adim:
                    renk_a = (128, 204, 148)
                    onek = "✓ "
                elif idx_a == akt_adim:
                    renk_a = (238, 216, 134)
                    onek = "▶ "
                else:
                    renk_a = (158, 166, 176)
                    onek = "  "
                ekran.blit(font_f1_kucuk.render(f"{onek}{adim_metin}", True, renk_a), (sx0, ry))
                ry += 18

            ry += 4
            gorev_ozet = [
                (gorev_1_tamam, f"G1 İSG [B] ({len(giyili_isg)}/3+)"),
                (gorev_2_tamam, "G2 Şekil [G]+Soğut"),
                (gorev_3_tamam, f"G3 Raf [E] ({len(raftaki_parcalar)}/1)"),
            ]
            g_satir = "  |  ".join([f"{'✓' if b else '○'} {m}" for b, m in gorev_ozet])
            ekran.blit(font_f1_kucuk.render(g_satir, True, (138, 224, 156) if odul_kazanildi else (226, 232, 238)), (sx0, ry))
            ry += 20

            pygame.draw.line(ekran, (72, 78, 86), (sx0, ry), (sag_rect.right - 14, ry), 1)
            ry += 7
            ekran.blit(font_f1_baslik.render("SÜRELER & PARÇA", True, (128, 204, 148)), (sx0, ry))
            ry += 20
            ekran.blit(font_f1_normal.render(f"Sıcaklık: {parca_T:.0f} °C  |  Şekil: {SEKILLER[sekil_idx]}", True, (238, 216, 134)), (sx0, ry))
            ry += 20

            hedef_is = max(0.5, hedef_isitma_suresi())
            ekran.blit(font_f1_kucuk.render(f"Isıtma  : {isitma_gecen:4.1f}/{hedef_isitma_suresi():4.1f}s{' [DURDU]' if isitma_tamam else ''}", True, (218, 134, 86)), (sx0, ry))
            cubuk_ciz(ekran, sx0 + 240, ry + 3, 210, 12, isitma_gecen / hedef_is, (218, 134, 86))
            ry += 19

            hedef_bk = max(0.5, hedef_bekleme_suresi())
            ekran.blit(font_f1_kucuk.render(f"Bekletme: {bekleme_gecen:4.1f}/{hedef_bekleme_suresi():4.1f}s{' [DURDU]' if bekleme_tamam else ''}", True, (128, 204, 148)), (sx0, ry))
            cubuk_ciz(ekran, sx0 + 240, ry + 3, 210, 12, bekleme_gecen / hedef_bk, (128, 204, 148))
            ry += 19

            hedef_sg = max(0.5, hedef_soguma_suresi(ort))
            ekran.blit(font_f1_kucuk.render(f"Soğuma  : {soguma_gecen:4.1f}/{hedef_soguma_suresi(ort):4.1f}s{' [DURDU]' if soguma_tamam else ''}", True, (138, 186, 212)), (sx0, ry))
            cubuk_ciz(ekran, sx0 + 240, ry + 3, 210, 12, soguma_gecen / hedef_sg, (138, 186, 212))
            ry += 20

            ekran.blit(font_f1_kucuk.render(f"Son Isıtma: {son_isitma_sure:4.1f} sn  |  Rafta: {len(raftaki_parcalar)} parça", True, (206, 212, 218)), (sx0, ry))

        if odul_ekrani_acik:
            gosterisli_odul_ekrani_ciz()

        alt_rect = pygame.Rect(14, fps_h - 50, fps_w - 28, 38)
        panel_ciz(ekran, alt_rect, 228, (72, 78, 86))
        ekran.blit(
            font_kucuk.render(
                "[WASD] Yürü | [Alt+Mouse] 360° İncele | [Alt+Enter] Tam Ekran | [F] TPS/FPS | [B] İSG | [E] İstasyon | [G] Tok Şekil | [F1] Panel | [Q] Çıkış",
                True, (176, 190, 204),
            ),
            (26, fps_h - 38),
        )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()