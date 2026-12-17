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
        "ozet": "850-1100°C östenitleme sonrası hızlı soğutmayla Martenzit sertliği",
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
        "ozet": "Ac3/Acm+45°C östenitleme sonrası durgun havada tane inceltme",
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
        "ozet": "150-650°C aralığında gevrekliği azaltıp tokluğu artırma",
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
        "ozet": "Ac1 civarında bekletip fırın içinde yavaş soğutarak talaşlı işlemeye hazırlama",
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
        "ozet": "~700°C'de uzun bekleme ile karbürleri küreselleştirip sünekliği artırma",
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
        "ozet": "540-650°C aralığında kalıntı iç gerilmeleri azaltma",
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
        "ozet": "Ms üstü banyoda sıcaklık eşitleyip çarpılmasız sertlik elde etme",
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
    {"ad": "Kurşun Banyosu", "renk": (118, 124, 134), "sure_katsayi": 2.05, "not": "Yüksek ısıl iletkenlik; homojen banyo"},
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
    ("C45", "Ötektoid Altı (%C < 0.8)", "Karbonlu Islah Çeliği (Mil, dişli, makine elemanı)"),
    ("42CrMo4", "Ötektoid Altı (~%1 Cr-Mo)", "Krom-Molibden Islah Çeliği (Ağır yük milleri ve dişliler)"),
    ("100Cr6", "Ötektoid Üstü (%C > 0.8)", "Kromlu Rulman Çeliği (Yüksek sertlik ve aşınma direnci)"),
    ("X210Cr12", "Ötektoid Üstü (~%12 Cr)", "Yüksek Kromlu Soğuk İş Takım Çeliği (Kesme/bükme kalıbı)"),
    ("16MnCr5", "Ötektoid Altı (~%1 Cr)", "Sementasyon Çeliği (Sert kabuk, tok çekirdek dişli/pim)"),
    ("51CrV4", "Ötektoid Altı (~%1 Cr-V)", "Krom-Vanadyum Yay Çeliği (Yüksek elastikiyet)"),
    ("X46Cr13", "Ötektoid Üstü (~%13 Cr)", "Martenzitik Paslanmaz Çelik (Korozyon dirençli bıçak/valf)"),
    ("34CrNiMo6", "Ötektoid Altı (~%1.5 Cr-Ni-Mo)", "Yüksek Dayanımlı Alaşımlı Islah Çeliği (Krank/şaft)"),
    ("C60", "Ötektoid Altı (%0.60 C)", "Orta-Yüksek Karbonlu Çelik (Genel makine ve yay parçası)"),
    ("105WCr6", "Ötektoid Üstü (~%1 Cr-W)", "Wolfram-Krom Takım Çeliği (Hassas ölçüm ve kesici takım)"),
]

SEKILLER = [
    "Ham Blok",
    "Çivi",
    "Lokma Takımı",
    "Alyan Anahtarı",
    "Çekiç",
    "Dişli Çark",
    "Mil Taslağı",
    "Lama",
]

KESITLER = [
    ("İnce (20 mm)", 0.85),
    ("Orta (50 mm)", 1.00),
    ("Kalın (100 mm)", 1.30),
]

ZAMAN_OLCEKLERI = [1.0, 5.0, 15.0]

ODA_X_MIN, ODA_X_MAX = -8.5, 8.5
ODA_Y_MIN, ODA_Y_MAX = -7.8, 7.2
DUVAR_Z = 2.85

ANTRASIT = (54, 60, 68)
ANTRASIT_KOYU = (36, 40, 46)
TEZGAH_UST = (88, 94, 104)
GRI_DUVAR = (74, 79, 86)
GRI_CATI = (54, 58, 64)

EKIPMANLAR = [
    {"id": "tezgah", "ad": "1. Malzeme Tezgâhı", "aciklama": "[E] ile al/bırak; seçili ham malzeme buradan alınır.", "tip": "masa", "x": -5.8, "y": 4.5, "w": 1.65, "d": 0.95, "h": 0.84, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "firin", "ad": "2. Isıtma Fırını", "aciklama": "[E] ile koy/al; parça fırın içine yerleşir.", "tip": "firin", "x": -2.9, "y": 4.6, "w": 1.75, "d": 1.15, "h": 1.42, "renk": (118, 66, 44), "ortam_idx": None},
    {"id": "bekleme", "ad": "3. Bekletme Tezgâhı", "aciklama": "[E] ile koy/al; sıcaklık homojenleşir.", "tip": "bekleme", "x": 0.0, "y": 4.6, "w": 1.65, "d": 0.95, "h": 0.86, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "sekil", "ad": "4. Şekil Verme Tezgâhı", "aciklama": "[E] ile koy/al | [G] ile Çivi, Lokma, Alyan, Çekiç, Dişli yap.", "tip": "sekil", "x": 2.9, "y": 4.5, "w": 1.65, "d": 1.05, "h": 1.05, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "raf", "ad": "5. Bitmiş Ürün Rafı", "aciklama": "[E] ile işlenen parçayı rafa bırak.", "tip": "raf", "x": 5.8, "y": 4.4, "w": 1.65, "d": 0.95, "h": 0.90, "renk": ANTRASIT, "ortam_idx": None},
    {"id": "bilgisayar", "ad": "6. Bilgi Bilgisayarı ([C])", "aciklama": "[C] tuşu ile 2B İstasyon + T-t Eğri Ekranını aç/kapat.", "tip": "bilgisayar", "x": 7.1, "y": 2.2, "w": 1.25, "d": 0.90, "h": 0.84, "renk": (48, 74, 108), "ortam_idx": None},
    {"id": "sog_0", "ad": "TUZLU SU HAVUZU", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -6.4, "y": -3.8, "w": 1.48, "d": 1.32, "h": 0.78, "renk": (48, 128, 178), "ortam_idx": 0},
    {"id": "sog_1", "ad": "SOĞUK SU HAVUZU", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -4.2, "y": -3.8, "w": 1.48, "d": 1.32, "h": 0.78, "renk": (36, 108, 168), "ortam_idx": 1},
    {"id": "sog_2", "ad": "YAĞ BANYOSU", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": -2.0, "y": -3.8, "w": 1.48, "d": 1.32, "h": 0.78, "renk": (182, 126, 28), "ortam_idx": 2},
    {"id": "sog_3", "ad": "SIVI TUZ BANYOSU", "aciklama": "[E] ile dolu soğutma havuzuna koy/al.", "tip": "tank", "x": 2.0, "y": -3.8, "w": 1.48, "d": 1.32, "h": 0.78, "renk": (176, 74, 82), "ortam_idx": 3},
    {"id": "sog_4", "ad": "KURŞUN BANYOSU", "aciklama": "[E] ile dolu kurşun havuzuna koy/al.", "tip": "tank", "x": 4.2, "y": -3.8, "w": 1.48, "d": 1.32, "h": 0.78, "renk": (118, 124, 134), "ortam_idx": 4},
    {"id": "sog_5", "ad": "DURGUN HAVA MASASI", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "masa", "x": 6.4, "y": -3.8, "w": 1.40, "d": 1.18, "h": 0.84, "renk": ANTRASIT, "ortam_idx": 5},
    {"id": "sog_6", "ad": "FIRIN İÇİ SOĞUTMA", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "firin", "x": 6.8, "y": -0.6, "w": 1.35, "d": 1.10, "h": 1.24, "renk": (118, 68, 46), "ortam_idx": 6},
]

DEKOR_NESNELER = [
    {"ad": "Yedek Silindir Blok", "x": -7.0, "y": 6.0, "w": 0.9, "d": 0.9, "h": 1.35, "renk": (68, 74, 82), "tip": "silindir"},
    {"ad": "Basınçlı Tüp Grubu", "x": -4.6, "y": 6.2, "w": 0.75, "d": 0.75, "h": 1.55, "renk": (74, 88, 80), "tip": "silindir"},
    {"ad": "Kablo Makarası", "x": 1.5, "y": 6.2, "w": 1.0, "d": 1.0, "h": 0.95, "renk": (108, 86, 58), "tip": "silindir"},
    {"ad": "Ağır Döküm Palet", "x": 4.6, "y": 6.2, "w": 1.2, "d": 0.85, "h": 0.65, "renk": (64, 70, 78), "tip": "kutu"},
]


def ses_sistemi_kur():
    sesler = {"firin": None, "cekic": None, "cos": None, "adim": None}
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=1024)
            pygame.mixer.init()
        sr = 22050
        rng = np.random.default_rng(2026)

        t_f = np.linspace(0, 2.2, int(sr * 2.2), endpoint=False)
        zarf_f = np.minimum(1.0, t_f / 0.2) * np.minimum(1.0, (2.2 - t_f) / 0.2)
        ugultu = 0.42 * np.sin(2 * np.pi * 62 * t_f) + 0.24 * np.sin(2 * np.pi * 124 * t_f)
        gurultu_f = rng.standard_normal(len(t_f)).astype(np.float64)
        alev = 0.16 * np.convolve(gurultu_f, np.ones(24, dtype=np.float64) / 24.0, mode="same")
        mono_f = np.clip((ugultu + alev) * zarf_f * 32767, -32767, 32767).astype(np.int16)
        sesler["firin"] = pygame.sndarray.make_sound(np.column_stack((mono_f, mono_f)))

        t_k = np.linspace(0, 0.36, int(sr * 0.36), endpoint=False)
        env1 = np.exp(-np.maximum(0.0, t_k - 0.02) * 28.0) * (1.0 - np.exp(-np.maximum(0.0, t_k - 0.02) * 280.0))
        tok1 = env1 * (0.95 * np.sin(2 * np.pi * 170 * t_k) + 0.55 * np.sin(2 * np.pi * 320 * t_k))
        mono_k = np.clip(tok1 * 32767, -32767, 32767).astype(np.int16)
        sesler["cekic"] = pygame.sndarray.make_sound(np.column_stack((mono_k, mono_k)))

        t_c = np.linspace(0, 0.85, int(sr * 0.85), endpoint=False)
        zarf_c = np.exp(-t_c * 1.8) * (1.0 - np.exp(-t_c * 45.0))
        cos_dalga = np.diff(np.concatenate(([0.0], rng.standard_normal(len(t_c)).astype(np.float64))))
        cos_dalga = cos_dalga / (np.max(np.abs(cos_dalga)) + 1e-6)
        mono_c = np.clip(cos_dalga * zarf_c * 0.75 * 32767, -32767, 32767).astype(np.int16)
        sesler["cos"] = pygame.sndarray.make_sound(np.column_stack((mono_c, mono_c)))

        t_a = np.linspace(0, 0.09, int(sr * 0.09), endpoint=False)
        zarf_a = np.exp(-t_a * 52.0) * (1.0 - np.exp(-t_a * 340.0))
        adim_s = zarf_a * (0.55 * np.sin(2 * np.pi * 130 * t_a) + 0.20 * rng.standard_normal(len(t_a)))
        mono_a = np.clip(adim_s * 0.65 * 32767, -32767, 32767).astype(np.int16)
        sesler["adim"] = pygame.sndarray.make_sound(np.column_stack((mono_a, mono_a)))
    except Exception:
        pass
    return sesler


def sicaklik_rengi(T):
    if T <= 80.0:
        return (148, 156, 168)
    oran = float(np.clip((T - 80.0) / 850.0, 0.0, 1.0))
    r = int(148 + 107 * min(1.0, oran * 1.45))
    g = int(156 * (1.0 - oran * 0.8) + 160 * (oran ** 1.9))
    b = int(168 * (1.0 - oran * 0.9) + 32 * (oran ** 2.4))
    return (int(np.clip(r, 0, 255)), int(np.clip(g, 0, 255)), int(np.clip(b, 0, 255)))


def golgele(renk, mesafe):
    f = float(np.clip(1.0 / (1.0 + mesafe * 0.042), 0.56, 1.0))
    return (int(renk[0] * f), int(renk[1] * f), int(renk[2] * f))


def panel_ciz(ekran, rect, alfa=230, kenar_renk=(115, 124, 134)):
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


def satir_bol(metin, font, max_gen):
    kelimeler = metin.split(" ")
    satirlar = []
    aktif = ""
    for kelime in kelimeler:
        aday = f"{aktif} {kelime}".strip()
        if font.size(aday)[0] <= max_gen or not aktif:
            aktif = aday
        else:
            satirlar.append(aktif)
            aktif = kelime
    if aktif:
        satirlar.append(aktif)
    return satirlar or [""]


def metin_satirla_ciz(ekran, metin, font, renk, x, y, max_gen, satir_araligi=18, max_y=None):
    for satir in satir_bol(metin, font, max_gen):
        if max_y is not None and y + font.get_height() > max_y:
            break
        ekran.blit(font.render(satir, True, renk), (x, y))
        y += satir_araligi
    return y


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
    pygame.init()
    sesler = ses_sistemi_kur()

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
    font_puan = pygame.font.SysFont("segoeui", 22, bold=True)
    font_sure_buyuk = pygame.font.SysFont("segoeui", 16, bold=True)
    font_baslik = pygame.font.SysFont("segoeui", 16, bold=True)
    font_normal = pygame.font.SysFont("segoeui", 14)
    font_kucuk = pygame.font.SysFont("segoeui", 13)
    font_havuz = pygame.font.SysFont("segoeui", 17, bold=True)

    font_f1_baslik = pygame.font.SysFont("segoeui", 17, bold=True)
    font_f1_normal = pygame.font.SysFont("segoeui", 15, bold=True)
    font_f1_kucuk = pygame.font.SysFont("segoeui", 13)

    px, py = 0.0, -1.0
    yaw = math.pi / 2.0
    pitch = 0.06
    fov = math.pi / 2.35
    odak = (fps_w * 0.5) / math.tan(fov * 0.5)
    pz = 0.0
    vz = 0.0
    egilme_oran = 0.0
    yurume_faz = 0.0
    darbe_etkisi = 0.0

    inceleme_yaw = math.pi
    inceleme_pitch = 0.12

    tps_modu = True
    near_z = 0.18
    kapi_acik = False
    zaman_sayaci = 0.0
    ses_aktif = True
    adim_ses_sayaci = 0.0

    celik_idx = 0
    islem_idx = 0
    ortam_idx = 0
    kesit_idx = 1
    sekil_idx = 0
    zaman_idx = 1
    simulasyon_aktif = True

    f1_panel_acik = True
    pdf_ekrani_acik = False
    odul_ekrani_acik = False

    puan = 0
    gorev_aktif = False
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
    son_soguma_sure = 0.0
    tt_gecmisi = [(0.0, 25.0)]
    tt_zaman = 0.0

    isitma_tamam = False
    bekleme_tamam = False
    soguma_tamam = False

    mesaj = "Hoş geldin! [V] ile Görevi Başlat | [C] ile 2B İstasyon & T-t Eğrisini Aç | [M] Ses Aç/Kapat"
    ses_buton_rect = pygame.Rect(0, 0, 1, 1)
    pc_buton_alanlari = []

    def ses_cal(anahtar):
        if not ses_aktif:
            return
        snd = sesler.get(anahtar)
        if snd:
            try:
                snd.play()
            except Exception:
                pass

    def ses_durumunu_degistir():
        nonlocal ses_aktif, mesaj
        ses_aktif = not ses_aktif
        if not ses_aktif:
            try:
                pygame.mixer.stop()
            except Exception:
                pass
            mesaj = "Ses KAPATILDI ([M] ile tekrar açabilirsin)."
        else:
            mesaj = "Ses AÇILDI ([M] ile kapatabilirsin)."
            ses_cal("adim")

    def gorevleri_kontrol_et():
        nonlocal gorev_1_tamam, gorev_2_tamam, gorev_3_tamam, puan
        nonlocal odul_kazanildi, odul_ekrani_acik, mesaj
        if not gorev_aktif:
            return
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
            if abs(nx - eq["x"]) < eq["w"] * 0.5 + yaricap and abs(ny - eq["y"]) < eq["d"] * 0.5 + yaricap:
                return True
        for dk in DEKOR_NESNELER:
            if abs(nx - dk["x"]) < dk["w"] * 0.5 + yaricap and abs(ny - dk["y"]) < dk["d"] * 0.5 + yaricap:
                return True
        return False

    def ekran_modunu_guncelle(yeni_tam_ekran, w_hedef=None, h_hedef=None):
        nonlocal tam_ekran, ekran, fps_w, fps_h, odak
        tam_ekran = yeni_tam_ekran
        if tam_ekran:
            ekran = pygame.display.set_mode((tam_w, tam_h), pygame.FULLSCREEN)
        else:
            ekran = pygame.display.set_mode((w_hedef or pencere_w, h_hedef or pencere_h), pygame.RESIZABLE)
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
            return "UYARI: ISITILMADAN SOĞUTMA", (224, 112, 112)
        if ort["ad"] in isl["ideal"]:
            if kesit_idx == 2 and ort["ad"] in ("Tuzlu Su", "Soğuk Su"):
                return "DİKKAT: ÇARPILMA RİSKİ", (228, 184, 72)
            return "UYGUN MÜHENDİSLİK", (118, 204, 138)
        if ort["ad"] in isl["riskli"]:
            return "RİSKLİ / SINIRDA", (228, 184, 72)
        return "UYGUN DEĞİL", (224, 112, 112)

    def yakin_ekipman():
        en_yakin, en_kucuk_d = None, 2.55
        for eq in EKIPMANLAR:
            d = math.hypot(eq["x"] - px, eq["y"] - py)
            if d < en_kucuk_d:
                en_kucuk_d = d
                en_yakin = eq
        return en_yakin

    def yakin_isg_urunu():
        en_yakin, en_kucuk_d = None, 3.10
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
            mesaj = "İSG ekipmanını [B] ile giyip çıkarmak için batı duvarına yaklaş."
            return
        iid = isg["id"]
        if iid not in giyili_isg:
            giyili_isg.add(iid)
            ses_cal("adim")
            if gorev_aktif:
                puan += 15
            mesaj = f"[B] ile '{isg['ad']}' GİYİLDİ! ({len(giyili_isg)}/{len(ISG_URUNLERI)})"
        else:
            giyili_isg.remove(iid)
            ses_cal("adim")
            mesaj = f"[B] ile '{isg['ad']}' çıkarıldı."
        gorevleri_kontrol_et()

    def degerlendir(ort):
        nonlocal puan, mesaj, isil_sogutma_tamamlandi_bu_tur, son_soguma_sure
        isl = aktif_islem()
        son_soguma_sure = hedef_soguma_suresi(ort)
        if ort["ad"] in isl["ideal"]:
            if gorev_aktif:
                puan += 50
            isil_sogutma_tamamlandi_bu_tur = True
            mesaj = "UYGUN SOĞUTMA! [E] ile alıp tezgâha veya rafa taşı."
        elif ort["ad"] in isl["riskli"]:
            if gorev_aktif:
                puan += 20
            isil_sogutma_tamamlandi_bu_tur = True
            mesaj = "RİSKLİ SOĞUTMA. [E] ile alıp tezgâha veya rafa taşı."
        else:
            if gorev_aktif:
                puan = max(0, puan - 25)
            mesaj = f"UYGUN DEĞİL! {isl['uygunsuz_not']} [E] ile al."
        gorevleri_kontrol_et()

    def etkilesim():
        nonlocal parca_konum, parca_T, ortam_idx, sekil_idx, mesaj
        nonlocal isitma_gecen, bekleme_gecen, soguma_gecen
        nonlocal isitma_tamam, bekleme_tamam, soguma_tamam
        nonlocal sekil_degistirildi_bu_tur, isil_sogutma_tamamlandi_bu_tur
        nonlocal pdf_ekrani_acik

        eq = yakin_ekipman()
        isl = aktif_islem()
        if not eq:
            mesaj = "İstasyon etkileşimi [E] için bir istasyona yaklaş."
            return

        eid = eq["id"]
        if eid == "bilgisayar":
            pdf_ekrani_acik = not pdf_ekrani_acik
            ses_cal("adim")
            mesaj = "2B İstasyon & T-t Eğri Ekranı açıldı [C]." if pdf_ekrani_acik else "2B Bilgi Ekranı kapatıldı."
            return

        if parca_konum == "elde":
            ses_cal("adim")
            if eid == "tezgah":
                parca_konum = "tezgah"
                mesaj = f"{CELIKLER[celik_idx][0]} Malzeme Tezgâhına bırakıldı."
            elif eid == "firin":
                parca_konum = "firin"
                isitma_gecen = 0.0
                isitma_tamam = False
                ses_cal("firin")
                mesaj = f"Parça fırına kondu ({isl['hedef_T']} °C)."
            elif eid == "bekleme":
                parca_konum = "bekleme"
                bekleme_gecen = 0.0
                bekleme_tamam = False
                mesaj = "Parça Bekletme Tezgâhına kondu."
            elif eid == "sekil":
                parca_konum = "sekil"
                mesaj = "Parça Şekil Verme Tezgâhında! [G] ile Çivi/Lokma/Alyan/Çekiç/Dişli yap."
            elif eid == "raf":
                raftaki_parcalar.append({"celik": CELIKLER[celik_idx][0], "sekil": SEKILLER[sekil_idx], "T": int(round(parca_T, 0))})
                parca_konum = "tezgah"
                parca_T = 25.0
                sekil_idx = 0
                isitma_gecen = bekleme_gecen = soguma_gecen = 0.0
                isitma_tamam = bekleme_tamam = soguma_tamam = False
                sekil_degistirildi_bu_tur = isil_sogutma_tamamlandi_bu_tur = False
                mesaj = "Parça 5. Bitmiş Ürün Rafına yerleştirildi!"
                gorevleri_kontrol_et()
            elif eq["ortam_idx"] is not None:
                ortam_idx = eq["ortam_idx"]
                parca_konum = "tank"
                soguma_gecen = 0.0
                soguma_tamam = False
                ses_cal("cos")
                mesaj = f"Parça {aktif_ortam()['ad']} havuzuna kondu!"
        else:
            ses_cal("adim")
            if eid == "tezgah" and parca_konum == "tezgah":
                parca_konum = "elde"
                mesaj = f"{CELIKLER[celik_idx][0]} tutma maşası ile alındı!"
            elif eid == "firin" and parca_konum == "firin":
                parca_konum = "elde"
                mesaj = f"Parça fırından tutma maşası ile alındı ({parca_T:.0f} °C)."
            elif eid == "bekleme" and parca_konum == "bekleme":
                parca_konum = "elde"
                mesaj = f"Parça bekleme tezgâhından tutma maşası ile alındı."
            elif eid == "sekil" and parca_konum == "sekil":
                parca_konum = "elde"
                mesaj = f"{SEKILLER[sekil_idx]} tutma maşası ile alındı."
            elif eq["ortam_idx"] is not None and parca_konum == "tank":
                parca_konum = "elde"
                mesaj = f"Parça havuzdan tutma maşası ile alındı ({parca_T:.0f} °C)."

    def sekil_degistir_tezgah():
        nonlocal sekil_idx, mesaj, sekil_degistirildi_bu_tur, puan, darbe_etkisi
        eq = yakin_ekipman()
        if eq and eq["id"] == "sekil" and parca_konum == "sekil":
            ses_cal("cekic")
            darbe_etkisi = 1.0
            sekil_idx = (sekil_idx + 1) % len(SEKILLER)
            if gorev_aktif and not sekil_degistirildi_bu_tur:
                sekil_degistirildi_bu_tur = True
                puan += 15
            mesaj = f"Tok-tok! Yeni şekil: {SEKILLER[sekil_idx]}"
            gorevleri_kontrol_et()
        else:
            mesaj = "Şekil değiştirmek için parçayı 4. Şekil Verme Tezgâhına [E] ile koy."

    def alt_basili_mi():
        k = pygame.key.get_pressed()
        return bool(k[pygame.K_LALT] or k[pygame.K_RALT])

    def kamera_frame():
        hedef_z = 1.05 - egilme_oran * 0.30 + pz
        if alt_basili_mi():
            r_mesafe = 2.35
            cwx = px + math.cos(inceleme_yaw) * math.cos(inceleme_pitch) * r_mesafe
            cwy = py + math.sin(inceleme_yaw) * math.cos(inceleme_pitch) * r_mesafe
            cwz = hedef_z + math.sin(inceleme_pitch) * r_mesafe

            fx, fy, fz = px - cwx, py - cwy, hedef_z - cwz
            boy = math.sqrt(fx * fx + fy * fy + fz * fz) + 1e-6
            fx, fy, fz = fx / boy, fy / boy, fz / boy

            rx, ry, rz = fy, -fx, 0.0
            r_boy = math.sqrt(rx * rx + ry * ry) + 1e-6
            rx, ry = rx / r_boy, ry / r_boy

            ux, uy, uz = ry * fz - rz * fy, rz * fx - rx * fz, rx * fy - ry * fx
            return (cwx, cwy, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

        cos_p, sin_p = math.cos(pitch), math.sin(pitch)
        fx, fy, fz = math.cos(yaw) * cos_p, math.sin(yaw) * cos_p, sin_p
        rx, ry, rz = math.sin(yaw), -math.cos(yaw), 0.0
        ux, uy, uz = ry * fz - rz * fy, rz * fx - rx * fz, rx * fy - ry * fx

        if tps_modu:
            tps_mesafe = 2.40
            cwz = 1.88 - egilme_oran * 0.42 + pz
            return (px - math.cos(yaw) * tps_mesafe, py - math.sin(yaw) * tps_mesafe, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

        return (px, py, 1.62 - egilme_oran * 0.48 + pz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz)

    def dunyadan_kameraya(wx, wy, wz, frame):
        (cwx, cwy, cwz), (fx, fy, fz), (rx, ry, rz), (ux, uy, uz) = frame
        dx, dy, dz = wx - cwx, wy - cwy, wz - cwz
        return (dx * rx + dy * ry + dz * rz, dx * fx + dy * fy + dz * fz, dx * ux + dy * uy + dz * uz)

    def kamera_noktasi(cam_x, cam_y, cam_z):
        if cam_y <= near_z:
            return None
        return (fps_w * 0.5 + (cam_x / cam_y) * odak, fps_h * 0.5 - (cam_z / cam_y) * odak)

    def kirpilmis_cokgen_ciz(noktalar_3d, renk, frame, kenar_renk=None, kalinlik=1):
        cam_pts = [dunyadan_kameraya(p[0], p[1], p[2], frame) for p in noktalar_3d]
        clipped = []
        n = len(cam_pts)
        for i in range(n):
            a, b = cam_pts[i], cam_pts[(i + 1) % n]
            a_in, b_in = a[1] >= near_z, b[1] >= near_z
            dy_c = b[1] - a[1]
            if a_in and b_in:
                clipped.append(b)
            elif a_in and not b_in and abs(dy_c) > 1e-6:
                t = (near_z - a[1]) / dy_c
                clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
            elif not a_in and b_in:
                if abs(dy_c) > 1e-6:
                    t = (near_z - a[1]) / dy_c
                    clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
                clipped.append(b)

        pts_2d = [(fps_w * 0.5 + (cx_c / cy_c) * odak, fps_h * 0.5 - (cz_c / cy_c) * odak) for cx_c, cy_c, cz_c in clipped if cy_c > near_z * 0.99]
        if len(pts_2d) >= 3:
            pygame.draw.polygon(ekran, renk, pts_2d)
            if kenar_renk and kalinlik > 0:
                pygame.draw.polygon(ekran, kenar_renk, pts_2d, kalinlik)

    def yuzey_metni_3d_ciz(metin, p_sol_alt, p_sag_alt, p_sag_ust, p_sol_ust, renk, frame):
        c_sa, c_da = dunyadan_kameraya(*p_sol_alt, frame), dunyadan_kameraya(*p_sag_alt, frame)
        c_du, c_su = dunyadan_kameraya(*p_sag_ust, frame), dunyadan_kameraya(*p_sol_ust, frame)
        if min(c_sa[1], c_da[1], c_du[1], c_su[1]) <= near_z:
            return
        s_sa, s_da, s_du, s_su = kamera_noktasi(*c_sa), kamera_noktasi(*c_da), kamera_noktasi(*c_du), kamera_noktasi(*c_su)
        if not (s_sa and s_da and s_du and s_su):
            return
        gen_px = math.hypot(s_da[0] - s_sa[0], s_da[1] - s_sa[1])
        yuk_px = math.hypot(s_su[0] - s_sa[0], s_su[1] - s_sa[1])
        if gen_px < 12 or yuk_px < 8:
            return
        fnt = pygame.font.SysFont("segoeui", int(np.clip(yuk_px * 0.72, 10, 96)), bold=True)
        surf = fnt.render(metin, True, renk)
        if surf.get_width() <= 0 or surf.get_height() <= 0:
            return
        hedef_w, hedef_h = max(8, int(gen_px * 0.90)), max(6, int(yuk_px * 0.65))
        if surf.get_width() > hedef_w:
            surf = pygame.transform.smoothscale(surf, (hedef_w, max(6, int(surf.get_height() * (hedef_w / surf.get_width())))))
        if surf.get_height() > hedef_h:
            surf = pygame.transform.smoothscale(surf, (max(8, int(surf.get_width() * (hedef_h / surf.get_height()))), hedef_h))
        mx = (s_sa[0] + s_da[0] + s_du[0] + s_su[0]) * 0.25
        my = (s_sa[1] + s_da[1] + s_du[1] + s_su[1]) * 0.25
        ekran.blit(surf, (int(mx) - surf.get_width() // 2, int(my) - surf.get_height() // 2))

    def kutu_3d_ciz(pts_alt_4, pts_ust_4, renk_ust, renk_yan, mesafe, frame, kenar_renk=(24, 28, 34), kalinlik=1):
        u_col, y_col, d_col = golgele(renk_ust, mesafe), golgele(renk_yan, mesafe), golgele(renk_yan, mesafe + 1.8)
        yuz_listesi = []
        for i in range(4):
            j = (i + 1) % 4
            mx = (pts_alt_4[i][0] + pts_alt_4[j][0] + pts_ust_4[j][0] + pts_ust_4[i][0]) * 0.25
            my = (pts_alt_4[i][1] + pts_alt_4[j][1] + pts_ust_4[j][1] + pts_ust_4[i][1]) * 0.25
            mz = (pts_alt_4[i][2] + pts_alt_4[j][2] + pts_ust_4[j][2] + pts_ust_4[i][2]) * 0.25
            yuz_listesi.append((dunyadan_kameraya(mx, my, mz, frame)[1], [pts_alt_4[i], pts_alt_4[j], pts_ust_4[j], pts_ust_4[i]], golgele(y_col, abs(i - 1) * 0.7)))
        yuz_listesi.append((dunyadan_kameraya(sum(p[0] for p in pts_ust_4) * 0.25, sum(p[1] for p in pts_ust_4) * 0.25, sum(p[2] for p in pts_ust_4) * 0.25, frame)[1], pts_ust_4, u_col))
        yuz_listesi.append((dunyadan_kameraya(sum(p[0] for p in pts_alt_4) * 0.25, sum(p[1] for p in pts_alt_4) * 0.25, sum(p[2] for p in pts_alt_4) * 0.25, frame)[1], list(reversed(pts_alt_4)), d_col))
        for _, pts_y, col_y in sorted(yuz_listesi, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts_y, col_y, frame, kenar_renk, kalinlik)

    def parca_kutu_ciz(cx_w, cy_w, z0, z1, w, d, renk_ust, renk_yan, mesafe, frame):
        hx, hy = w * 0.5, d * 0.5
        a = [(cx_w - hx, cy_w - hy, z0), (cx_w + hx, cy_w - hy, z0), (cx_w + hx, cy_w + hy, z0), (cx_w - hx, cy_w + hy, z0)]
        u = [(cx_w - hx, cy_w - hy, z1), (cx_w + hx, cy_w - hy, z1), (cx_w + hx, cy_w + hy, z1), (cx_w - hx, cy_w + hy, z1)]
        kutu_3d_ciz(a, u, renk_ust, renk_yan, mesafe, frame, (26, 30, 36), 1)

    def silindir_ciz(cx_w, cy_w, z0, z1, r, renk_ust, renk_yan, mesafe, frame, seg=14):
        alt = [(cx_w + math.cos(2 * math.pi * k / seg) * r, cy_w + math.sin(2 * math.pi * k / seg) * r, z0) for k in range(seg)]
        ust = [(cx_w + math.cos(2 * math.pi * k / seg) * r, cy_w + math.sin(2 * math.pi * k / seg) * r, z1) for k in range(seg)]
        y_col, u_col = golgele(renk_yan, mesafe), golgele(renk_ust, mesafe)
        yan = []
        for k in range(seg):
            nk = (k + 1) % seg
            mx = (alt[k][0] + alt[nk][0] + ust[nk][0] + ust[k][0]) * 0.25
            my = (alt[k][1] + alt[nk][1] + ust[nk][1] + ust[k][1]) * 0.25
            mz = (alt[k][2] + alt[nk][2] + ust[nk][2] + ust[k][2]) * 0.25
            yan.append((dunyadan_kameraya(mx, my, mz, frame)[1], [alt[k], alt[nk], ust[nk], ust[k]]))
        for _, pts_y in sorted(yan, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts_y, y_col, frame, (26, 30, 36), 1)
        kirpilmis_cokgen_ciz(ust, u_col, frame, (150, 158, 168), 1)

    def cokgen_prizma_ciz(cx_w, cy_w, z_alt, h, ofsetler, T, frame, olcek=1.0):
        cwx, cwy, _ = frame[0]
        mesafe = math.hypot(cx_w - cwx, cy_w - cwy)
        alt_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt) for ox, oy in ofsetler]
        ust_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt + h * olcek) for ox, oy in ofsetler]
        u_col = golgele(sicaklik_rengi(T), mesafe)
        y_col = golgele((96, 104, 116), mesafe)
        n = len(ofsetler)
        for i in range(n):
            j = (i + 1) % n
            kirpilmis_cokgen_ciz([alt_pts[i], alt_pts[j], ust_pts[j], ust_pts[i]], y_col, frame, (28, 32, 38), 1)
        kirpilmis_cokgen_ciz(ust_pts, u_col, frame, (220, 226, 232), 1)

    def celik_parca_ciz(cx_w, cy_w, z_alt, T, sekil_adi, frame, olcek=1.0):
        if sekil_adi == "Çivi":
            pts = [(-0.28, -0.09), (-0.22, -0.09), (-0.22, -0.025), (0.20, -0.025), (0.30, 0.0), (0.20, 0.025), (-0.22, 0.025), (-0.22, 0.09), (-0.28, 0.09)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.06, pts, T, frame, olcek)
        elif sekil_adi == "Lokma Takımı":
            silindir_ciz(cx_w - 0.14 * olcek, cy_w, z_alt, z_alt + 0.18 * olcek, 0.09 * olcek, sicaklik_rengi(T), (92, 98, 108), 2.0, frame, 10)
            silindir_ciz(cx_w + 0.06 * olcek, cy_w, z_alt, z_alt + 0.14 * olcek, 0.075 * olcek, sicaklik_rengi(T), (92, 98, 108), 2.0, frame, 10)
            silindir_ciz(cx_w + 0.22 * olcek, cy_w, z_alt, z_alt + 0.12 * olcek, 0.06 * olcek, sicaklik_rengi(T), (92, 98, 108), 2.0, frame, 10)
        elif sekil_adi == "Alyan Anahtarı":
            pts = [(-0.24, -0.04), (0.24, -0.04), (0.24, 0.04), (-0.16, 0.04), (-0.16, 0.22), (-0.24, 0.22)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.06, pts, T, frame, olcek)
        elif sekil_adi == "Çekiç":
            parca_kutu_ciz(cx_w, cy_w - 0.12 * olcek, z_alt, z_alt + 0.09 * olcek, 0.07 * olcek, 0.34 * olcek, (124, 88, 56), (92, 62, 38), 2.0, frame)
            parca_kutu_ciz(cx_w, cy_w + 0.08 * olcek, z_alt, z_alt + 0.12 * olcek, 0.28 * olcek, 0.11 * olcek, sicaklik_rengi(T), (84, 90, 98), 2.0, frame)
        elif sekil_adi == "Dişli Çark":
            pts = []
            for k in range(16):
                aci = (2.0 * math.pi * k) / 16.0
                r_ic = 0.14
                r_dis = 0.21 if k % 2 == 0 else 0.15
                pts.append((math.cos(aci) * r_ic, math.sin(aci) * r_ic))
                pts.append((math.cos(aci) * r_dis, math.sin(aci) * r_dis))
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.12, pts, T, frame, olcek)
        elif sekil_adi == "Mil Taslağı":
            pts = [(-0.34, -0.07), (-0.15, -0.10), (0.15, -0.10), (0.34, -0.07), (0.34, 0.07), (0.15, 0.10), (-0.15, 0.10), (-0.34, 0.07)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.12, pts, T, frame, olcek)
        elif sekil_adi == "Lama":
            pts = [(-0.36, -0.11), (0.36, -0.11), (0.36, 0.11), (-0.36, 0.11)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.07, pts, T, frame, olcek)
        else:
            pts = [(-0.20, -0.14), (0.20, -0.14), (0.20, 0.14), (-0.20, 0.14)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.16, pts, T, frame, olcek)

    def fps_iki_el_ve_masa_ciz():
        if tps_modu or alt_basili_mi():
            return
        sal_x = math.sin(yurume_faz * 0.5) * 11.0
        sal_y = abs(math.cos(yurume_faz * 0.5)) * 9.0
        dar_y = darbe_etkisi * 20.0

        eldivenli = "eldiven" in giyili_isg
        ten_ana = (224, 154, 42) if eldivenli else (186, 134, 102)
        ten_koyu = (168, 106, 22) if eldivenli else (138, 94, 68)
        bilek_renk = (238, 184, 52) if eldivenli else (178, 184, 192)

        def tek_el_ciz(ax, ay, sag_mi):
            yon = 1 if sag_mi else -1
            manşet = [
                (ax + yon * 36, fps_h + 22),
                (ax + yon * 168, fps_h + 22),
                (ax + yon * 82, ay + 44),
                (ax - yon * 34, ay + 52),
            ]
            pygame.draw.polygon(ekran, bilek_renk, manşet)
            pygame.draw.polygon(ekran, (32, 34, 38), manşet, 3)
            if eldivenli:
                pygame.draw.line(ekran, (42, 46, 54), (ax - yon * 26, ay + 36), (ax + yon * 74, ay + 28), 8)

            avuc = pygame.Rect(ax - 66, ay - 46, 132, 98)
            pygame.draw.ellipse(ekran, ten_ana, avuc)
            pygame.draw.ellipse(ekran, (34, 30, 28), avuc, 3)

            for ox, oy in [(-42, -68), (-14, -76), (16, -72), (42, -58)]:
                pygame.draw.line(ekran, ten_ana, (ax + ox, ay - 22), (ax + ox, ay + oy), 24)
                pygame.draw.circle(ekran, ten_koyu, (ax + ox, ay + oy), 12)
                if eldivenli:
                    pygame.draw.line(ekran, ten_koyu, (ax + ox - 8, ay + oy * 0.55), (ax + ox + 8, ay + oy * 0.55), 2)

            pygame.draw.line(ekran, ten_ana, (ax - yon * 46, ay - 10), (ax - yon * 86, ay - 44), 24)
            pygame.draw.circle(ekran, ten_koyu, (ax - yon * 86, ay - 44), 12)

        sol_x = int(fps_w * 0.25 + sal_x)
        sol_y = int(fps_h * 0.82 + sal_y + dar_y)
        sag_x = int(fps_w * 0.75 + sal_x)
        sag_y = int(fps_h * 0.80 + sal_y + dar_y)

        masa_uc_x = int(fps_w * 0.50 + sal_x * 0.6)
        masa_uc_y = int(fps_h * 0.57 + sal_y * 0.6 + dar_y)
        percin_x = int(masa_uc_x)
        percin_y = int(masa_uc_y + 42)
        if parca_konum == "elde":
            pygame.draw.line(ekran, (62, 66, 72), (sol_x + 18, sol_y - 28), (percin_x, percin_y), 11)
            pygame.draw.line(ekran, (78, 84, 92), (sag_x - 18, sag_y - 28), (percin_x, percin_y), 11)
            pygame.draw.polygon(ekran, (92, 98, 108), [(percin_x - 6, percin_y), (masa_uc_x - 42, masa_uc_y - 8), (masa_uc_x - 28, masa_uc_y - 22), (percin_x + 2, percin_y - 4)])
            pygame.draw.polygon(ekran, (108, 114, 124), [(percin_x + 6, percin_y), (masa_uc_x + 42, masa_uc_y - 8), (masa_uc_x + 28, masa_uc_y - 22), (percin_x - 2, percin_y - 4)])
            pygame.draw.circle(ekran, (168, 174, 184), (percin_x, percin_y), 10)
            pygame.draw.circle(ekran, (30, 34, 40), (percin_x, percin_y), 10, 2)

            p_renk = sicaklik_rengi(parca_T)
            pygame.draw.rect(ekran, p_renk, (masa_uc_x - 34, masa_uc_y - 24, 68, 30), border_radius=6)
            pygame.draw.rect(ekran, (30, 34, 40), (masa_uc_x - 34, masa_uc_y - 24, 68, 30), 2, border_radius=6)
            t_etiket = font_baslik.render(f"{CELIKLER[celik_idx][0]} | {SEKILLER[sekil_idx]} ({parca_T:.0f} °C)", True, (250, 232, 168))
            ekran.blit(t_etiket, (masa_uc_x - t_etiket.get_width() // 2, masa_uc_y - 54))

        tek_el_ciz(sol_x, sol_y, False)
        tek_el_ciz(sag_x, sag_y, True)

    def karakter_ciz(frame):
        if not tps_modu and not alt_basili_mi():
            return
        (cwx, cwy, _), _, _, _ = frame
        mes = math.hypot(px - cwx, py - cwy)
        fx, fy = math.cos(yaw), math.sin(yaw)
        rx, ry = math.sin(yaw), -math.cos(yaw)
        on_tarafa_bakiliyor = ((cwx - px) * fx + (cwy - py) * fy) > 0.25

        def w_nokta(ileri_o, sag_o, z_o):
            return (px + fx * ileri_o + rx * sag_o, py + fy * ileri_o + ry * sag_o, pz + z_o)

        egil_z = egilme_oran * 0.34
        darbe_z = darbe_etkisi * 0.05
        salinim = math.sin(yurume_faz) * 0.14

        is_kiyafeti = "tulum" in giyili_isg
        pant_u = (52, 76, 108) if is_kiyafeti else (42, 47, 55)
        pant_y = (38, 58, 84) if is_kiyafeti else (30, 34, 40)
        ust_u = (62, 96, 138) if is_kiyafeti else (48, 72, 104)
        ust_y = (46, 74, 108) if is_kiyafeti else (34, 54, 78)
        ten_u, ten_y = (182, 134, 102), (140, 98, 72)
        el_u = (222, 166, 50) if "eldiven" in giyili_isg else ten_u
        el_y = (176, 128, 36) if "eldiven" in giyili_isg else ten_y

        parcalar = []

        def parca_ekle(ileri_o, sag_o, z0, z1, r_i, r_s, r_ust, r_yan, seg=14):
            cx_p, cy_p, cz_p = w_nokta(ileri_o, sag_o, (z0 + z1) * 0.5)
            derinlik = dunyadan_kameraya(cx_p, cy_p, cz_p, frame)[1]
            parcalar.append((derinlik, ileri_o, sag_o, z0, z1, r_i, r_s, r_ust, r_yan, seg))

        kalca_z = 0.88 - egil_z * 0.45 - darbe_z * 0.5
        for idx_b, sag_m in enumerate((-0.12, 0.12)):
            adim_o = salinim if idx_b == 0 else -salinim
            parca_ekle(0.03 + adim_o, sag_m, 0.0, 0.12, 0.11, 0.08, (46, 50, 56), (32, 35, 40), 12)
            parca_ekle(adim_o * 0.4, sag_m, 0.12, kalca_z, 0.095, 0.095, pant_u, pant_y, 12)

        g_ust = 1.44 - egil_z - darbe_z
        parca_ekle(0.0, 0.0, kalca_z - 0.04, g_ust - 0.16, 0.16, 0.21, ust_u, ust_y, 16)
        parca_ekle(0.0, 0.0, g_ust - 0.18, g_ust, 0.17, 0.25, ust_u, ust_y, 16)

        bilek_z = g_ust - 0.42
        uzan = 0.26 if parca_konum == "elde" else 0.0
        for idx_k, sag_m in enumerate((-0.29, 0.29)):
            kol_ad = (-salinim * 0.7) if idx_k == 0 else (salinim * 0.7)
            parca_ekle(kol_ad * 0.4, sag_m, g_ust - 0.18, g_ust - 0.02, 0.085, 0.085, ust_u, ust_y, 12)
            parca_ekle(kol_ad * 0.7 + uzan * 0.65, sag_m * 0.96, bilek_z, g_ust - 0.16, 0.072, 0.072, (186, 190, 198), (150, 154, 162), 12)
            parca_ekle(kol_ad * 0.7 + uzan, sag_m * 0.95, bilek_z - 0.10, bilek_z, 0.062, 0.062, el_u, el_y, 12)

        parca_ekle(0.0, 0.0, g_ust, g_ust + 0.09, 0.078, 0.078, ten_u, ten_y, 12)
        k_alt, k_ust = g_ust + 0.085, g_ust + 0.34
        parca_ekle(0.01, 0.0, k_alt, k_ust, 0.115, 0.110, ten_u, ten_y, 16)
        parca_ekle(0.002, 0.0, k_ust - 0.09, k_ust + 0.03, 0.122, 0.116, (28, 24, 22), (20, 17, 16), 16)
        if "baret" in giyili_isg:
            parca_ekle(0.01, 0.0, k_ust - 0.01, k_ust + 0.08, 0.135, 0.128, (236, 188, 52), (190, 146, 30), 16)

        for _, ileri_o, sag_o, z0, z1, r_i, r_s, r_ust, r_yan, seg in sorted(parcalar, key=lambda p: p[0], reverse=True):
            alt = [w_nokta(ileri_o + math.cos(2 * math.pi * k / seg) * r_i, sag_o + math.sin(2 * math.pi * k / seg) * r_s, z0) for k in range(seg)]
            ust = [w_nokta(ileri_o + math.cos(2 * math.pi * k / seg) * r_i, sag_o + math.sin(2 * math.pi * k / seg) * r_s, z1) for k in range(seg)]
            yan = []
            for k in range(seg):
                nk = (k + 1) % seg
                mx = (alt[k][0] + alt[nk][0] + ust[nk][0] + ust[k][0]) * 0.25
                my = (alt[k][1] + alt[nk][1] + ust[nk][1] + ust[k][1]) * 0.25
                mz = (alt[k][2] + alt[nk][2] + ust[nk][2] + ust[k][2]) * 0.25
                yan.append((dunyadan_kameraya(mx, my, mz, frame)[1], [alt[k], alt[nk], ust[nk], ust[k]]))
            for _, pts_y in sorted(yan, key=lambda item: item[0], reverse=True):
                kirpilmis_cokgen_ciz(pts_y, golgele(r_yan, mes), frame, (22, 26, 32), 1)
            kirpilmis_cokgen_ciz(ust, golgele(r_ust, mes), frame, (130, 138, 148), 1)

        if "yelek" in giyili_isg:
            yelek_renk = golgele((242, 206, 48), mes)
            ref_renk = (245, 250, 255)
            kirpilmis_cokgen_ciz([
                w_nokta(0.175, -0.17, kalca_z + 0.04),
                w_nokta(0.175, 0.17, kalca_z + 0.04),
                w_nokta(0.182, 0.18, g_ust - 0.04),
                w_nokta(0.182, -0.18, g_ust - 0.04),
            ], yelek_renk, frame, (36, 36, 32), 2)
            for s_band in (-0.09, 0.09):
                kirpilmis_cokgen_ciz([
                    w_nokta(0.186, s_band - 0.024, kalca_z + 0.05),
                    w_nokta(0.186, s_band + 0.024, kalca_z + 0.05),
                    w_nokta(0.190, s_band + 0.026, g_ust - 0.05),
                    w_nokta(0.190, s_band - 0.026, g_ust - 0.05),
                ], ref_renk, frame, (80, 90, 100), 1)
            for yan_yon in (-1.0, 1.0):
                kirpilmis_cokgen_ciz([
                    w_nokta(-0.14, yan_yon * 0.225, kalca_z + 0.16),
                    w_nokta(0.16, yan_yon * 0.225, kalca_z + 0.16),
                    w_nokta(0.16, yan_yon * 0.232, kalca_z + 0.24),
                    w_nokta(-0.14, yan_yon * 0.232, kalca_z + 0.24),
                ], ref_renk, frame, (40, 40, 36), 1)

        if on_tarafa_bakiliyor:
            yuz_z = (k_alt + k_ust) * 0.5 + 0.01
            for sag_g in (-0.038, 0.038):
                p_goz = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.118, sag_g, yuz_z + 0.025), frame))
                if p_goz:
                    r_g = max(2, int(22.0 / max(0.5, mes)))
                    pygame.draw.circle(ekran, (245, 248, 252), (int(p_goz[0]), int(p_goz[1])), r_g)
                    pygame.draw.circle(ekran, (28, 34, 44), (int(p_goz[0]), int(p_goz[1])), max(1, r_g // 2))
            p_burun = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.128, 0.0, yuz_z - 0.005), frame))
            if p_burun:
                r_b = max(2, int(16.0 / max(0.5, mes)))
                pygame.draw.circle(ekran, (148, 102, 74), (int(p_burun[0]), int(p_burun[1])), r_b)
            p_agiz = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.118, 0.0, yuz_z - 0.042), frame))
            if p_agiz:
                pygame.draw.line(ekran, (112, 48, 48), (int(p_agiz[0]) - max(2, int(14.0 / max(0.5, mes))), int(p_agiz[1])), (int(p_agiz[0]) + max(2, int(14.0 / max(0.5, mes))), int(p_agiz[1])), 2)
            for sag_kl in (-0.116, 0.116):
                p_kulak = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.01, sag_kl, yuz_z + 0.005), frame))
                if p_kulak:
                    r_kl = max(2, int(18.0 / max(0.5, mes)))
                    pygame.draw.circle(ekran, (154, 108, 80), (int(p_kulak[0]), int(p_kulak[1])), r_kl)

            if "gozluk" in giyili_isg:
                p_g_sol = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.126, -0.042, yuz_z + 0.025), frame))
                p_g_sag = kamera_noktasi(*dunyadan_kameraya(*w_nokta(0.126, 0.042, yuz_z + 0.025), frame))
                if p_g_sol and p_g_sag:
                    gw = max(6, int(34.0 / max(0.5, mes)))
                    gh = max(4, int(18.0 / max(0.5, mes)))
                    for gx_c, gy_c in (p_g_sol, p_g_sag):
                        cam_rect = pygame.Rect(int(gx_c) - gw // 2, int(gy_c) - gh // 2, gw, gh)
                        pygame.draw.rect(ekran, (132, 224, 248), cam_rect, border_radius=3)
                        pygame.draw.rect(ekran, (36, 44, 54), cam_rect, 2, border_radius=3)
                    pygame.draw.line(ekran, (36, 44, 54), (int(p_g_sol[0]), int(p_g_sol[1])), (int(p_g_sag[0]), int(p_g_sag[1])), 2)

        if parca_konum == "elde":
            celik_parca_ciz(px + fx * 0.42, py + fy * 0.42, bilek_z - 0.04, parca_T, SEKILLER[sekil_idx], frame, olcek=0.8)

    def isg_nesnesi_ciz(isg, frame):
        wx, cy_w, cz_w = ODA_X_MIN + 0.08, isg["y"], isg["z"]
        mes = math.hypot(wx - frame[0][0], cy_w - frame[0][1])
        giyildi = isg["id"] in giyili_isg
        col = golgele((92, 112, 98) if giyildi else isg["renk"], mes)
        kirpilmis_cokgen_ciz([(wx, cy_w - 0.14, cz_w - 0.10), (wx, cy_w + 0.14, cz_w - 0.10), (wx, cy_w + 0.14, cz_w + 0.12), (wx, cy_w - 0.14, cz_w + 0.12)], col, frame, (235, 240, 246), 2)
        p_et = kamera_noktasi(*dunyadan_kameraya(ODA_X_MIN + 0.14, cy_w, cz_w + 0.28, frame))
        if p_et and mes < 15.0:
            t_i = font_kucuk.render(f"{isg['ad']} {'[GİYİLİ]' if giyildi else '([B])'}", True, (138, 224, 156) if giyildi else (242, 214, 128))
            ekran.blit(t_i, (int(p_et[0]) - t_i.get_width() // 2, int(p_et[1])))

    def ekipman_ciz_3d(eq, frame):
        w, d, h, x, y, tip = eq["w"], eq["d"], eq["h"], eq["x"], eq["y"], eq["tip"]
        mes = math.hypot(x - frame[0][0], y - frame[0][1])
        if tip == "masa" or tip == "bekleme":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h - 0.08, 0.08, 0.08, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, h - 0.16, h - 0.08, w * 0.94, d * 0.90, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, TEZGAH_UST, ANTRASIT, mes, frame)
            tabla_z = h
        elif tip == "firin":
            parca_kutu_ciz(x, y, 0.0, 0.35, w * 0.94, d * 0.94, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, 0.35, h, w, d, (124, 72, 48), (88, 48, 32), mes, frame)
            parca_kutu_ciz(x, y, h, h + 0.08, w * 1.04, d * 1.04, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x + w * 0.25, y, h + 0.08, h + 0.42, 0.22, 0.22, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            ates = (232, 102, 28) if parca_konum == "firin" else (136, 56, 24)
            kirpilmis_cokgen_ciz([(x - w * 0.26, y - d * 0.515, 0.52), (x + w * 0.26, y - d * 0.515, 0.52), (x + w * 0.26, y - d * 0.515, 0.98), (x - w * 0.26, y - d * 0.515, 0.98)], golgele(ates, mes), frame, (240, 165, 65), 1)
            for d_i in range(4):
                faz = (zaman_sayaci * 0.85 + d_i * 0.25) % 1.0
                dx = math.sin(zaman_sayaci * 1.4 + d_i * 1.7) * 0.14
                dz = h + 0.48 + faz * 0.95
                p_duman = kamera_noktasi(*dunyadan_kameraya(x + w * 0.25 + dx, y, dz, frame))
                if p_duman and mes < 20.0:
                    yaricap = max(4, int((10 + faz * 16) * (6.0 / max(2.2, mes))))
                    alfa = int((1.0 - faz) * (155 if parca_konum == "firin" else 90))
                    duman_surf = pygame.Surface((yaricap * 2, yaricap * 2), pygame.SRCALPHA)
                    renk_d = (110, 114, 120, alfa) if parca_konum == "firin" else (130, 134, 140, alfa)
                    pygame.draw.circle(duman_surf, renk_d, (yaricap, yaricap), yaricap)
                    ekran.blit(duman_surf, (int(p_duman[0]) - yaricap, int(p_duman[1]) - yaricap))
            tabla_z = h + 0.75
        elif tip == "sekil":
            parca_kutu_ciz(x, y, 0.0, 0.68, w * 0.92, d * 0.90, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, 0.68, 0.80, w, d, TEZGAH_UST, ANTRASIT, mes, frame)
            parca_kutu_ciz(x, y, 0.80, h, w * 0.62, d * 0.62, (112, 118, 128), (72, 78, 86), mes, frame)
            tabla_z = h
        elif tip == "raf":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h + 0.65, 0.08, 0.08, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, 0.35, 0.42, w, d, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, h - 0.07, h, w, d, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            tabla_z = h + 0.65
        elif tip == "bilgisayar":
            parca_kutu_ciz(x, y, 0.0, h - 0.08, w * 0.92, d * 0.88, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, TEZGAH_UST, ANTRASIT, mes, frame)
            parca_kutu_ciz(x + 0.15, y, h, h + 0.56, 0.12, 0.72, (36, 42, 48), (22, 26, 32), mes, frame)
            kirpilmis_cokgen_ciz([(x + 0.08, y - 0.30, h + 0.08), (x + 0.08, y + 0.30, h + 0.08), (x + 0.08, y + 0.30, h + 0.50), (x + 0.08, y - 0.30, h + 0.50)], (48, 128, 188), frame, (200, 232, 255), 2)
            tabla_z = h + 0.68
        else:
            dk = 0.08
            parca_kutu_ciz(x, y, 0.0, 0.10, w, d, ANTRASIT, ANTRASIT_KOYU, mes, frame)
            s_u = golgele((min(255, eq["renk"][0] + 24), min(255, eq["renk"][1] + 24), min(255, eq["renk"][2] + 24)), mes)
            parca_kutu_ciz(x, y, 0.10, h - 0.04, w - dk * 2, d - dk * 2, s_u, golgele(eq["renk"], mes), mes, frame)
            parca_kutu_ciz(x, y - d * 0.5 + dk * 0.5, 0.10, h, w, dk, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x, y + d * 0.5 - dk * 0.5, 0.10, h, w, dk, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x - w * 0.5 + dk * 0.5, y, 0.10, h, dk, d - dk * 2, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            parca_kutu_ciz(x + w * 0.5 - dk * 0.5, y, 0.10, h, dk, d - dk * 2, TEZGAH_UST, ANTRASIT_KOYU, mes, frame)
            tabla_z = h

        if eq["id"] == "tezgah" and parca_konum == "tezgah":
            celik_parca_ciz(x, y, h, parca_T, SEKILLER[sekil_idx], frame)
        if (eq["id"] == "firin" and parca_konum == "firin") or (eq["id"] == "bekleme" and parca_konum == "bekleme") or (eq["id"] == "sekil" and parca_konum == "sekil") or (eq["ortam_idx"] == ortam_idx and parca_konum == "tank"):
            celik_parca_ciz(x, y, 0.62 if eq["id"] == "firin" else (h - 0.02 if tip == "tank" else h), parca_T, SEKILLER[sekil_idx], frame)
        if eq["id"] == "raf" and raftaki_parcalar:
            for idx_r, rp in enumerate(raftaki_parcalar[-6:]):
                celik_parca_ciz(x - 0.45 + (idx_r % 3) * 0.45, y - 0.15 + (idx_r // 3) * 0.30, h, rp["T"], rp["sekil"], frame, olcek=0.65)

        pr = kamera_noktasi(*dunyadan_kameraya(x, y, tabla_z + 0.32, frame))
        if pr and mes < 18.0:
            f_etiket = font_havuz if tip == "tank" else font_kucuk
            renk_et = (255, 240, 165) if tip == "tank" else (238, 224, 168)
            yazi = f_etiket.render(eq["ad"], True, renk_et)
            ekran.blit(yazi, (int(pr[0]) - yazi.get_width() // 2, int(pr[1])))

    def pdf_bilgi_ekrani_ciz():
        nonlocal pc_buton_alanlari
        pc_buton_alanlari = []
        karartma = pygame.Surface((fps_w, fps_h), pygame.SRCALPHA)
        karartma.fill((6, 11, 18, 236))
        ekran.blit(karartma, (0, 0))

        kart = pygame.Rect(16, 14, fps_w - 32, fps_h - 28)
        pygame.draw.rect(ekran, (11, 19, 31), kart, border_radius=10)
        pygame.draw.rect(ekran, (96, 168, 214), kart, 2, border_radius=10)

        isl = aktif_islem()
        ort = aktif_ortam()
        c_kod, c_sinif, c_acik = CELIKLER[celik_idx]
        h_is, h_bk, h_sg = hedef_isitma_suresi(), hedef_bekleme_suresi(), hedef_soguma_suresi(ort)

        sol_w = max(255, int(kart.width * 0.25))
        orta_w = max(320, int(kart.width * 0.31))
        sag_w = kart.width - sol_w - orta_w - 48
        x_sol = kart.x + 14
        x_orta = x_sol + sol_w + 10
        x_sag = x_orta + orta_w + 10
        y_top = kart.y + 12

        celik_kutu = pygame.Rect(x_sol, y_top, sol_w, 96)
        panel_ciz(ekran, celik_kutu, 235, (68, 92, 114))
        ekran.blit(font_baslik.render("1. ÇELİK SINIFI", True, (92, 198, 244)), (celik_kutu.x, celik_kutu.y - 20))
        sinif_secenekleri = [
            ("Ötektoid Altı (%C < 0.8)", "Ac3 + 40-60°C östenitleme", False),
            ("Ötektoid Üstü (%C > 0.8)", "Ac1-Acm arası; karbür ağına dikkat", True),
        ]
        sy = celik_kutu.y + 12
        for s_bas, s_alt, ustu_mu in sinif_secenekleri:
            aktif_s = ("Üstü" in c_sinif) == ustu_mu
            r_btn = pygame.Rect(celik_kutu.x + 10, sy - 2, sol_w - 20, 36)
            pc_buton_alanlari.append((r_btn, "sinif", ustu_mu))
            pygame.draw.circle(ekran, (44, 132, 242) if aktif_s else (92, 104, 118), (celik_kutu.x + 22, sy + 8), 5)
            pygame.draw.circle(ekran, (220, 232, 244), (celik_kutu.x + 22, sy + 8), 5, 1)
            ekran.blit(font_kucuk.render(s_bas, True, (242, 246, 250)), (celik_kutu.x + 34, sy))
            ekran.blit(font_kucuk.render(s_alt, True, (176, 192, 208)), (celik_kutu.x + 42, sy + 15))
            sy += 42

        islem_kutu = pygame.Rect(x_sol, celik_kutu.bottom + 24, sol_w, 268)
        panel_ciz(ekran, islem_kutu, 235, (68, 92, 114))
        ekran.blit(font_baslik.render("2. ISIL İŞLEM TÜRÜ", True, (236, 134, 86)), (islem_kutu.x, islem_kutu.y - 20))
        iy = islem_kutu.y + 8
        for idx_i, item_i in enumerate(ISLEMLER):
            if iy + 32 > islem_kutu.bottom - 4:
                break
            aktif_i = (idx_i == islem_idx)
            r_btn = pygame.Rect(islem_kutu.x + 8, iy - 1, sol_w - 16, 33)
            pc_buton_alanlari.append((r_btn, "islem", idx_i))
            pygame.draw.circle(ekran, (44, 132, 242) if aktif_i else (92, 104, 118), (islem_kutu.x + 18, iy + 8), 5)
            pygame.draw.circle(ekran, (220, 232, 244), (islem_kutu.x + 18, iy + 8), 5, 1)
            ekran.blit(font_kucuk.render(f"{item_i['ad']} ({item_i['hedef_T']}°C)", True, (242, 246, 250)), (islem_kutu.x + 30, iy))
            metin_satirla_ciz(ekran, item_i["mikroyapi"], font_kucuk, (164, 180, 196), islem_kutu.x + 36, iy + 14, sol_w - 46, 14, islem_kutu.bottom - 2)
            iy += 36

        ort_kutu = pygame.Rect(x_sol, islem_kutu.bottom + 24, sol_w, max(120, kart.bottom - (islem_kutu.bottom + 34)))
        panel_ciz(ekran, ort_kutu, 235, (68, 92, 114))
        ekran.blit(font_baslik.render("3. SOĞUTMA ORTAMI", True, (118, 204, 138)), (ort_kutu.x, ort_kutu.y - 20))
        oy = ort_kutu.y + 8
        for idx_o, item_o in enumerate(SOGUTMA_ORTAMLARI):
            if oy + 26 > ort_kutu.bottom - 4:
                break
            aktif_o = (idx_o == ortam_idx)
            r_btn = pygame.Rect(ort_kutu.x + 8, oy - 1, sol_w - 16, 26)
            pc_buton_alanlari.append((r_btn, "ortam", idx_o))
            pygame.draw.circle(ekran, (44, 132, 242) if aktif_o else (92, 104, 118), (ort_kutu.x + 18, oy + 7), 5)
            pygame.draw.circle(ekran, (220, 232, 244), (ort_kutu.x + 18, oy + 7), 5, 1)
            ekran.blit(font_kucuk.render(f"{item_o['ad']} — {item_o['not']}", True, (232, 238, 244)), (ort_kutu.x + 30, oy))
            oy += 27

        ekran.blit(font_baslik.render("Isıtma (Fırın) -> Bekletme -> Soğutma Hücresi", True, (242, 246, 250)), (x_orta + orta_w // 2 - 175, y_top - 4))
        hucre_rect = pygame.Rect(x_orta, y_top + 18, orta_w, 336)
        panel_ciz(ekran, hucre_rect, 235, (68, 92, 114))

        firin_ic = pygame.Rect(hucre_rect.x + 18, hucre_rect.y + 14, orta_w - 36, 146)
        pygame.draw.rect(ekran, (36, 20, 12), firin_ic, border_radius=8)
        pygame.draw.rect(ekran, (232, 118, 34), firin_ic, 3, border_radius=8)
        ekran.blit(font_kucuk.render("ISITMA FIRINI (Bekletme: Sıcaklık her yere dağılsın)", True, (250, 186, 92)), (firin_ic.x + 12, firin_ic.y + 8))

        p_renk_2d = sicaklik_rengi(parca_T)
        px_c, py_c = firin_ic.centerx, firin_ic.centery + 12
        blok_pts = [
            (px_c - 34, py_c - 22),
            (px_c - 8, py_c - 28),
            (px_c + 24, py_c - 24),
            (px_c + 38, py_c - 4),
            (px_c + 30, py_c + 22),
            (px_c - 10, py_c + 26),
            (px_c - 36, py_c + 14),
        ]
        pygame.draw.polygon(ekran, p_renk_2d, blok_pts)
        pygame.draw.polygon(ekran, (244, 248, 252), blok_pts, 2)

        havuz_ic = pygame.Rect(hucre_rect.x + 18, firin_ic.bottom + 14, orta_w - 36, 112)
        pygame.draw.rect(ekran, (24, 56, 76), havuz_ic, border_radius=6)
        pygame.draw.rect(ekran, (92, 142, 172), havuz_ic, 2, border_radius=6)
        ekran.blit(font_kucuk.render(f"SOĞUTMA ORTAMI: {ort['ad']} ({c_kod} | {SEKILLER[sekil_idx]})", True, (226, 242, 252)), (havuz_ic.x + 10, havuz_ic.y + 8))

        safha_adi = "Isıtma" if parca_konum == "firin" else ("Bekletme" if parca_konum == "bekleme" else ("Soğutma" if parca_konum == "tank" else "Hazır"))
        durum_sat = f"Parça: {parca_T:.0f} °C  |  Safha: {safha_adi}"
        t_dur = font_sure_buyuk.render(durum_sat, True, (250, 224, 96))
        ekran.blit(t_dur, (hucre_rect.centerx - t_dur.get_width() // 2, hucre_rect.bottom - 26))

        by = hucre_rect.bottom + 10
        bw = (orta_w - 18) // 4
        b0 = pygame.Rect(x_orta, by, bw, 36)
        b1 = pygame.Rect(x_orta + bw + 6, by, bw, 36)
        b2 = pygame.Rect(x_orta + (bw + 6) * 2, by, bw, 36)
        b3 = pygame.Rect(x_orta + (bw + 6) * 3, by, bw, 36)
        pc_buton_alanlari.extend([(b0, "test_baslat", None), (b1, "sogut_gec", None), (b2, "devam_et", None), (b3, "sifirla", None)])
        pygame.draw.rect(ekran, (214, 118, 34), b0, border_radius=5)
        pygame.draw.rect(ekran, (22, 146, 86), b1, border_radius=5)
        pygame.draw.rect(ekran, (46, 56, 68), b2, border_radius=5)
        pygame.draw.rect(ekran, (52, 62, 74), b3, border_radius=5)
        ekran.blit(font_kucuk.render("Testi Başlat", True, (255, 248, 232)), (b0.centerx - 32, b0.y + 10))
        ekran.blit(font_kucuk.render("Soğutmaya Geç", True, (245, 250, 248)), (b1.centerx - 38, b1.y + 10))
        ekran.blit(font_kucuk.render("Devam Et", True, (226, 234, 242)), (b2.centerx - 24, b2.y + 10))
        ekran.blit(font_kucuk.render("Sıfırla", True, (226, 234, 242)), (b3.centerx - 16, b3.y + 10))

        ekran.blit(font_baslik.render("Zaman - Sıcaklık Çevrim Eğrisi (T-t)", True, (242, 246, 250)), (x_sag + sag_w // 2 - 125, y_top - 4))
        graf_rect = pygame.Rect(x_sag, y_top + 18, sag_w, 384)
        panel_ciz(ekran, graf_rect, 235, (68, 92, 114))

        sol_p, sag_p, ust_p, alt_p = 44, 18, 18, 34
        gx0 = graf_rect.x + sol_p
        gy0 = graf_rect.y + ust_p
        gw = max(80, graf_rect.width - sol_p - sag_p)
        gh = max(80, graf_rect.height - ust_p - alt_p)
        pygame.draw.rect(ekran, (14, 24, 38), (gx0, gy0, gw, gh))
        pygame.draw.rect(ekran, (92, 116, 140), (gx0, gy0, gw, gh), 1)

        max_t_eksen = 1000.0
        max_z_eksen = max(60.0, tt_zaman + 20.0)
        for t_val in range(0, 1001, 200):
            yy_g = gy0 + gh - int((t_val / max_t_eksen) * gh)
            pygame.draw.line(ekran, (34, 48, 66), (gx0, yy_g), (gx0 + gw, yy_g), 1)
            ekran.blit(font_kucuk.render(str(t_val), True, (168, 184, 200)), (graf_rect.x + 8, yy_g - 8))
        for i_z in range(5):
            z_val = (max_z_eksen * i_z) / 4.0
            xx_g = gx0 + int((i_z / 4.0) * gw)
            pygame.draw.line(ekran, (34, 48, 66), (xx_g, gy0), (xx_g, gy0 + gh), 1)
            ekran.blit(font_kucuk.render(f"{z_val:.0f}", True, (168, 184, 200)), (xx_g - 10, gy0 + gh + 5))

        ekran.blit(font_kucuk.render("Zaman (s)", True, (212, 224, 236)), (gx0 + gw // 2 - 28, graf_rect.bottom - 16))
        if len(tt_gecmisi) >= 2:
            cizgi_pts = [
                (gx0 + min(gw, int((z_pt / max_z_eksen) * gw)), gy0 + gh - int(np.clip(t_pt, 0.0, max_t_eksen) / max_t_eksen * gh))
                for z_pt, t_pt in tt_gecmisi[-180:]
            ]
            pygame.draw.lines(ekran, (246, 152, 46), False, cizgi_pts, 3)
            pygame.draw.circle(ekran, (255, 220, 120), cizgi_pts[-1], 5)

        rapor_x = x_orta
        rapor_w = kart.right - x_orta - 14
        ry = max(by + 44, graf_rect.bottom + 10)

        rapor_kutu = pygame.Rect(rapor_x, ry, rapor_w, 56)
        pygame.draw.rect(ekran, (18, 52, 74), rapor_kutu, border_radius=6)
        pygame.draw.rect(ekran, (72, 178, 236), rapor_kutu, 2, border_radius=6)
        rapor_metni = (
            f"SÜRELER ({ort['ad']} | Hız: {ZAMAN_OLCEKLERI[zaman_idx]}x): "
            f"Isıtma {isitma_gecen:.1f}/{h_is:.1f}s  |  Bekletme {bekleme_gecen:.1f}/{h_bk:.1f}s  |  Soğutma {soguma_gecen:.1f}/{h_sg:.1f}s"
        )
        metin_satirla_ciz(ekran, rapor_metni, font_sure_buyuk, (226, 246, 255), rapor_kutu.x + 10, rapor_kutu.y + 8, rapor_w - 20, 20, rapor_kutu.bottom - 4)

        uygun_mu = ort["ad"] in isl["ideal"]
        uyari_kutu = pygame.Rect(rapor_x, rapor_kutu.bottom + 8, rapor_w, 34)
        pygame.draw.rect(ekran, (22, 62, 38) if uygun_mu else (82, 24, 28), uyari_kutu, border_radius=6)
        pygame.draw.rect(ekran, (118, 224, 146) if uygun_mu else (228, 88, 96), uyari_kutu, 2, border_radius=6)
        uyari_yazi = (
            f"UYGUN SEÇİM: {isl['ad']} için {ort['ad']} uygun ({isl['uygun_not']})"
            if uygun_mu
            else f"HATALI / DİKKAT: {isl['ad']} için {ort['ad']} — {isl['uygunsuz_not']} (İdeal: {', '.join(isl['ideal'])})"
        )
        metin_satirla_ciz(ekran, uyari_yazi, font_kucuk, (188, 248, 204) if uygun_mu else (255, 198, 198), uyari_kutu.x + 10, uyari_kutu.y + 8, rapor_w - 20, 16, uyari_kutu.bottom - 2)

        ozet_kutu = pygame.Rect(rapor_x, uyari_kutu.bottom + 8, rapor_w, max(62, kart.bottom - (uyari_kutu.bottom + 16)))
        panel_ciz(ekran, ozet_kutu, 235, (68, 92, 114))
        oy_o = ozet_kutu.y + 8
        oy_o = metin_satirla_ciz(ekran, f"Çevrim Safhaları: 1) Isıtma ({h_is:.1f}s) -> 2) Bekletme ({h_bk:.1f}s) -> 3) Soğutma ({h_sg:.1f}s) | [C] / [Esc] Kapat", font_kucuk, (214, 226, 238), ozet_kutu.x + 10, oy_o, rapor_w - 20, 16, ozet_kutu.bottom - 4)
        metin_satirla_ciz(ekran, f"Seçili İşlem Özeti: {isl['ozet']} | Malzeme: {c_kod} ({c_acik})", font_kucuk, (176, 194, 212), ozet_kutu.x + 10, oy_o, rapor_w - 20, 16, ozet_kutu.bottom - 4)

    def gosterisli_odul_ekrani_ciz():
        karartma = pygame.Surface((fps_w, fps_h), pygame.SRCALPHA)
        karartma.fill((6, 8, 12, 180))
        ekran.blit(karartma, (0, 0))
        kart = pygame.Rect(fps_w // 2 - 340, fps_h // 2 - 155, 680, 310)
        pygame.draw.rect(ekran, (34, 28, 14), kart, border_radius=14)
        pygame.draw.rect(ekran, (255, 212, 74), kart, 4, border_radius=14)
        t1 = font_odul_alt.render("★ TÜM GÖREVLER BAŞARIYLA TAMAMLANDI ★", True, (255, 224, 110))
        t2 = font_odul_baslik.render("KAZANDIĞIN ÖDÜL: ÇİFT MAAŞ", True, (255, 248, 205))
        t3 = font_normal.render(f"Toplam Puan: {puan}  |  Kapatmak için [Esc] bas", True, (220, 232, 224))
        ekran.blit(t1, (kart.centerx - t1.get_width() // 2, kart.y + 42))
        ekran.blit(t2, (kart.centerx - t2.get_width() // 2, kart.y + 115))
        ekran.blit(t3, (kart.centerx - t3.get_width() // 2, kart.y + 225))

    def duvar_ve_cati_ciz(frame):
        cwx, cwy, _ = frame[0]
        paneller = [
            (math.hypot(0.0 - cwx, ODA_Y_MAX - cwy), [(ODA_X_MIN, ODA_Y_MAX, 0.0), (ODA_X_MAX, ODA_Y_MAX, 0.0), (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(ODA_X_MIN - cwx, 0.0 - cwy), [(ODA_X_MIN, ODA_Y_MIN, 0.0), (ODA_X_MIN, ODA_Y_MAX, 0.0), (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MIN, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(ODA_X_MAX - cwx, 0.0 - cwy), [(ODA_X_MAX, ODA_Y_MAX, 0.0), (ODA_X_MAX, ODA_Y_MIN, 0.0), (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z), (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(-4.5 - cwx, ODA_Y_MIN - cwy), [(ODA_X_MIN, ODA_Y_MIN, 0.0), (-1.05, ODA_Y_MIN, 0.0), (-1.05, ODA_Y_MIN, DUVAR_Z), (ODA_X_MIN, ODA_Y_MIN, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(4.5 - cwx, ODA_Y_MIN - cwy), [(1.05, ODA_Y_MIN, 0.0), (ODA_X_MAX, ODA_Y_MIN, 0.0), (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z), (1.05, ODA_Y_MIN, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
            (math.hypot(0.0 - cwx, ODA_Y_MIN - cwy), [(-1.05, ODA_Y_MIN, 2.15), (1.05, ODA_Y_MIN, 2.15), (1.05, ODA_Y_MIN, DUVAR_Z), (-1.05, ODA_Y_MIN, DUVAR_Z)], GRI_DUVAR, (104, 110, 118), 1),
        ]
        kirpilmis_cokgen_ciz([(ODA_X_MIN, ODA_Y_MIN, DUVAR_Z), (ODA_X_MAX, ODA_Y_MIN, DUVAR_Z), (ODA_X_MAX, ODA_Y_MAX, DUVAR_Z), (ODA_X_MIN, ODA_Y_MAX, DUVAR_Z)], GRI_CATI, frame, (86, 92, 100), 1)
        for _, pts, col, k_col, kal in sorted(paneller, key=lambda item: item[0], reverse=True):
            kirpilmis_cokgen_ciz(pts, col, frame, k_col, kal)

        if not kapi_acik:
            kirpilmis_cokgen_ciz([(-1.05, ODA_Y_MIN + 0.03, 0.0), (1.05, ODA_Y_MIN + 0.03, 0.0), (1.05, ODA_Y_MIN + 0.03, 2.15), (-1.05, ODA_Y_MIN + 0.03, 2.15)], ANTRASIT, frame, (196, 158, 62), 2)

        for isg in ISG_URUNLERI:
            isg_nesnesi_ciz(isg, frame)

        kirpilmis_cokgen_ciz([(-3.2, ODA_Y_MAX - 0.04, 1.25), (3.2, ODA_Y_MAX - 0.04, 1.25), (3.2, ODA_Y_MAX - 0.04, 2.55), (-3.2, ODA_Y_MAX - 0.04, 2.55)], (24, 28, 34), frame, (242, 198, 72), 3)
        yuzey_metni_3d_ciz("YILMAZ STEEL", (-2.65, ODA_Y_MAX - 0.06, 1.80), (2.65, ODA_Y_MAX - 0.06, 1.80), (2.65, ODA_Y_MAX - 0.06, 2.42), (-2.65, ODA_Y_MAX - 0.06, 2.42), (248, 212, 92), frame)
        yuzey_metni_3d_ciz("ISIL İŞLEM ATÖLYESİ", (-2.25, ODA_Y_MAX - 0.06, 1.32), (2.25, ODA_Y_MAX - 0.06, 1.32), (2.25, ODA_Y_MAX - 0.06, 1.72), (-2.25, ODA_Y_MAX - 0.06, 1.72), (212, 222, 232), frame)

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
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if ses_buton_rect.collidepoint(event.pos):
                    ses_durumunu_degistir()
                elif pdf_ekrani_acik:
                    for b_rect, b_tur, b_val in pc_buton_alanlari:
                        if b_rect.collidepoint(event.pos):
                            if b_tur == "sinif":
                                hedef_ustu = bool(b_val)
                                for idx_c, c_item in enumerate(CELIKLER):
                                    if ("Üstü" in c_item[1]) == hedef_ustu:
                                        celik_idx = idx_c
                                        break
                            elif b_tur == "islem":
                                islem_idx = int(b_val)
                            elif b_tur == "ortam":
                                ortam_idx = int(b_val)
                            elif b_tur == "test_baslat":
                                parca_konum = "firin"
                                parca_T = 25.0
                                isitma_gecen = bekleme_gecen = soguma_gecen = 0.0
                                isitma_tamam = bekleme_tamam = soguma_tamam = False
                                tt_gecmisi = [(0.0, 25.0)]
                                tt_zaman = 0.0
                                simulasyon_aktif = True
                                ses_cal("firin")
                            elif b_tur == "sogut_gec":
                                parca_konum = "tank"
                                soguma_gecen = 0.0
                                soguma_tamam = False
                                simulasyon_aktif = True
                                ses_cal("cos")
                            elif b_tur == "devam_et":
                                simulasyon_aktif = True
                            elif b_tur == "sifirla":
                                parca_konum = "tezgah"
                                parca_T = 25.0
                                isitma_gecen = bekleme_gecen = soguma_gecen = 0.0
                                isitma_tamam = bekleme_tamam = soguma_tamam = False
                                tt_gecmisi = [(0.0, 25.0)]
                                tt_zaman = 0.0
                            break
            elif event.type == pygame.MOUSEMOTION and fare_kilitli and not pdf_ekrani_acik:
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
                    continue
                if pdf_ekrani_acik:
                    if event.key in (pygame.K_c, pygame.K_ESCAPE):
                        pdf_ekrani_acik = False
                    elif event.key == pygame.K_1:
                        celik_idx = (celik_idx + 1) % len(CELIKLER)
                    elif event.key == pygame.K_2:
                        islem_idx = (islem_idx + 1) % len(ISLEMLER)
                    elif event.key == pygame.K_3:
                        ortam_idx = (ortam_idx + 1) % len(SOGUTMA_ORTAMLARI)
                    continue
                if odul_ekrani_acik and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
                    odul_ekrani_acik = False
                    continue
                if event.key == pygame.K_q:
                    calisiyor = False
                elif event.key == pygame.K_m:
                    ses_durumunu_degistir()
                elif event.key == pygame.K_c:
                    pdf_ekrani_acik = not pdf_ekrani_acik
                elif event.key == pygame.K_v:
                    gorev_aktif = True
                    puan = 0
                    gorev_1_tamam = gorev_2_tamam = gorev_3_tamam = False
                    odul_kazanildi = False
                    ses_cal("adim")
                    mesaj = "GÖREV BAŞLATILDI! Puan 0'dan başladı. İSG [B] -> Şekil [G] -> Soğut -> Raf [E]."
                elif event.key == pygame.K_f:
                    tps_modu = not tps_modu
                elif event.key == pygame.K_F1:
                    f1_panel_acik = not f1_panel_acik
                elif event.key == pygame.K_ESCAPE:
                    fare_kilitli = not fare_kilitli
                    pygame.event.set_grab(fare_kilitli)
                    pygame.mouse.set_visible(not fare_kilitli)
                elif event.key == pygame.K_SPACE and pz <= 0.001:
                    vz = 4.6
                    ses_cal("adim")
                elif event.key == pygame.K_o:
                    kapi_acik = not kapi_acik
                    ses_cal("adim")
                elif event.key == pygame.K_b:
                    isg_giy_veya_cikar()
                elif event.key == pygame.K_e:
                    etkilesim()
                elif event.key == pygame.K_g:
                    sekil_degistir_tezgah()
                elif event.key == pygame.K_1:
                    celik_idx = (celik_idx + 1) % len(CELIKLER)
                elif event.key == pygame.K_2:
                    islem_idx = (islem_idx + 1) % len(ISLEMLER)
                elif event.key == pygame.K_3:
                    ortam_idx = (ortam_idx + 1) % len(SOGUTMA_ORTAMLARI)
                elif event.key == pygame.K_4:
                    kesit_idx = (kesit_idx + 1) % len(KESITLER)
                elif event.key == pygame.K_t:
                    zaman_idx = (zaman_idx + 1) % len(ZAMAN_OLCEKLERI)

        if not pdf_ekrani_acik:
            tuslar = pygame.key.get_pressed()
            egil_hedef = 1.0 if (tuslar[pygame.K_LCTRL] or tuslar[pygame.K_RCTRL]) else 0.0
            egilme_oran += (egil_hedef - egilme_oran) * min(1.0, dt * 12.0)
            if pz > 0.0 or vz > 0.0:
                pz += vz * dt
                vz -= 12.5 * dt
                if pz <= 0.0:
                    pz = vz = 0.0
            ileri = (1.0 if tuslar[pygame.K_w] else 0.0) - (1.0 if tuslar[pygame.K_s] else 0.0)
            yan = (1.0 if tuslar[pygame.K_d] else 0.0) - (1.0 if tuslar[pygame.K_a] else 0.0)
            if ileri != 0.0 or yan != 0.0:
                hiz = 3.6 * dt
                vx = (math.cos(yaw) * ileri + math.sin(yaw) * yan) * hiz
                vy = (math.sin(yaw) * ileri - math.cos(yaw) * yan) * hiz
                if not carpisma_var_mi(px + vx, py):
                    px += vx
                if not carpisma_var_mi(px, py + vy):
                    py += vy
                yurume_faz += dt * 11.0
                adim_ses_sayaci += dt
                if adim_ses_sayaci >= 0.42 and pz <= 0.001:
                    adim_ses_sayaci = 0.0
                    ses_cal("adim")
            else:
                yurume_faz = 0.0
                adim_ses_sayaci = 0.35

        isl, ort = aktif_islem(), aktif_ortam()
        sim_dt = dt * ZAMAN_OLCEKLERI[zaman_idx]
        if simulasyon_aktif:
            if parca_konum == "firin" and not isitma_tamam:
                hedef_is = hedef_isitma_suresi()
                isitma_gecen = min(hedef_is, isitma_gecen + sim_dt)
                parca_T = 25.0 + (float(isl["hedef_T"]) - 25.0) * (isitma_gecen / max(0.5, hedef_is))
                if isitma_gecen >= hedef_is:
                    isitma_tamam = True
            elif parca_konum == "bekleme" and not bekleme_tamam:
                bekleme_gecen = min(hedef_bekleme_suresi(), bekleme_gecen + sim_dt)
                if bekleme_gecen >= hedef_bekleme_suresi():
                    bekleme_tamam = True
            elif parca_konum == "tank" and not soguma_tamam:
                hedef_sg = hedef_soguma_suresi(ort)
                soguma_gecen = min(hedef_sg, soguma_gecen + sim_dt)
                parca_T = max(25.0, float(isl["hedef_T"]) - (float(isl["hedef_T"]) - 25.0) * (soguma_gecen / max(0.5, hedef_sg)))
                if soguma_gecen >= hedef_sg:
                    soguma_tamam = True
                    parca_T = 25.0
                    degerlendir(ort)
            tt_zaman += sim_dt
            if not tt_gecmisi or abs(tt_zaman - tt_gecmisi[-1][0]) >= 0.4 or abs(parca_T - tt_gecmisi[-1][1]) >= 8.0:
                tt_gecmisi.append((round(tt_zaman, 1), round(parca_T, 1)))

        frame = kamera_frame()
        (cwx, cwy, cwz), (fx, fy, fz), _, _ = frame
        ekran.fill((22, 25, 29))
        ufuk_y = int(np.clip(fps_h * 0.5 + (fz / max(0.15, math.hypot(fx, fy))) * odak, 0, fps_h))
        pygame.draw.rect(ekran, (38, 41, 46), (0, ufuk_y, fps_w, fps_h - ufuk_y))

        for gx in range(-8, 9):
            c1, c2 = dunyadan_kameraya(float(gx), float(ODA_Y_MIN), 0.0, frame), dunyadan_kameraya(float(gx), float(ODA_Y_MAX), 0.0, frame)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 56, 62), p1, p2, 1)
        for gy in range(-7, 8):
            c1, c2 = dunyadan_kameraya(float(ODA_X_MIN), float(gy), 0.0, frame), dunyadan_kameraya(float(ODA_X_MAX), float(gy), 0.0, frame)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 56, 62), p1, p2, 1)

        duvar_ve_cati_ciz(frame)
        for dk in DEKOR_NESNELER:
            mes = math.hypot(dk["x"] - cwx, dk["y"] - cwy)
            if dk["tip"] == "silindir":
                silindir_ciz(dk["x"], dk["y"], 0.0, dk["h"], dk["w"] * 0.45, dk["renk"], ANTRASIT_KOYU, mes, frame)
            else:
                parca_kutu_ciz(dk["x"], dk["y"], 0.0, dk["h"], dk["w"], dk["d"], dk["renk"], ANTRASIT_KOYU, mes, frame)

        for eq in sorted(EKIPMANLAR, key=lambda e: math.hypot(e["x"] - cwx, e["y"] - cwy), reverse=True):
            ekipman_ciz_3d(eq, frame)

        karakter_ciz(frame)
        fps_iki_el_ve_masa_ciz()

        c_kod, c_cr, c_tur = CELIKLER[celik_idx]
        yon_m, yon_a = yon_adi(yaw)
        ust_rect = pygame.Rect(14, 12, fps_w - 28, 92)
        panel_ciz(ekran, ust_rect, 232)

        ses_buton_rect = pygame.Rect(fps_w - 146, 18, 122, 30)
        pygame.draw.rect(ekran, (26, 48, 34) if ses_aktif else (52, 28, 28), ses_buton_rect, border_radius=6)
        pygame.draw.rect(ekran, (118, 204, 138) if ses_aktif else (224, 112, 112), ses_buton_rect, 2, border_radius=6)
        ekran.blit(font_kucuk.render(f"SES: {'AÇIK' if ses_aktif else 'KAPALI'} [M]", True, (158, 236, 174) if ses_aktif else (240, 142, 142)), (ses_buton_rect.x + 10, ses_buton_rect.y + 6))

        puan_kutu = pygame.Rect(fps_w - 336, 18, 182, 76)
        pygame.draw.rect(ekran, (48, 38, 16), puan_kutu, border_radius=8)
        pygame.draw.rect(ekran, (250, 204, 72), puan_kutu, 2, border_radius=8)
        ekran.blit(font_kucuk.render("OYUN PUANI", True, (250, 204, 72)), (puan_kutu.x + 12, puan_kutu.y + 6))
        ekran.blit(font_puan.render(f"{puan} PUAN", True, (255, 240, 165)), (puan_kutu.x + 12, puan_kutu.y + 28))
        ekran.blit(font_kucuk.render(f"Kesit [4]: {aktif_kesit()[0]}", True, (186, 214, 194)), (puan_kutu.x + 12, puan_kutu.y + 54))

        kart_w = max(510, puan_kutu.left - 34) // 3
        for idx_k, (bas, deg, renk_k) in enumerate([
            ("MALZEME [1]", f"{c_kod} ({c_cr})", (232, 194, 96)),
            ("İŞLEM [2]", f"{isl['ad']} — {isl['hedef_T']} °C", (236, 134, 86)),
            ("SOĞUTMA [3]", f"{ort['ad']}", (118, 198, 224)),
        ]):
            kr = pygame.Rect(24 + idx_k * kart_w, 18, kart_w - 10, 52)
            pygame.draw.rect(ekran, (30, 36, 44), kr, border_radius=6)
            pygame.draw.rect(ekran, renk_k, kr, 2, border_radius=6)
            ekran.blit(font_kucuk.render(bas, True, renk_k), (kr.x + 10, kr.y + 5))
            ekran.blit(font_baslik.render(deg, True, (242, 246, 250)), (kr.x + 10, kr.y + 24))

        ekran.blit(font_normal.render(f"Durum: {mesaj}  |  {yon_m} {yon_a}°", True, (226, 232, 238)), (26, 77))

        g_rect = pygame.Rect(14, fps_h - 204, 350, 144)
        panel_ciz(ekran, g_rect, 230, (250, 204, 72) if gorev_aktif else (115, 124, 134))
        ekran.blit(font_f1_baslik.render("GÖREVLER" + (" (AKTİF)" if gorev_aktif else " ([V] Başlat)"), True, (250, 204, 72)), (g_rect.x + 14, g_rect.y + 10))
        ekran.blit(font_f1_kucuk.render(f"{'✓' if gorev_1_tamam else '○'} G1: 3+ İSG Ekipmanı Giy [B] ({len(giyili_isg)}/3)", True, (138, 224, 156) if gorev_1_tamam else (226, 232, 238)), (g_rect.x + 14, g_rect.y + 42))
        ekran.blit(font_f1_kucuk.render(f"{'✓' if gorev_2_tamam else '○'} G2: Şekil [G] + Soğutma Yap", True, (138, 224, 156) if gorev_2_tamam else (226, 232, 238)), (g_rect.x + 14, g_rect.y + 72))
        ekran.blit(font_f1_kucuk.render(f"{'✓' if gorev_3_tamam else '○'} G3: Ürünü Rafa Koy [E] ({len(raftaki_parcalar)}/1)", True, (138, 224, 156) if gorev_3_tamam else (226, 232, 238)), (g_rect.x + 14, g_rect.y + 102))

        if f1_panel_acik:
            ana_w = min(660, max(560, fps_w // 2 + 55))
            ana_x = fps_w - ana_w - 14
            ana_y = 110
            ana_h = fps_h - ana_y - 60

            sol_sutun_w = 266
            aciklama_h = 128
            ust_kutu_h = (ana_h - aciklama_h - 16) // 2
            alt_kutu_h = ana_h - aciklama_h - 16 - ust_kutu_h

            ostenit_rect = pygame.Rect(ana_x, ana_y, sol_sutun_w, ust_kutu_h)
            panel_ciz(ekran, ostenit_rect, 236, (138, 212, 236))
            ox0, oy = ostenit_rect.x + 12, ostenit_rect.y + 10
            ostenit_durum = "ÖSTENİT FAZDA" if parca_T >= 723.0 else ("GEÇİŞ BÖLGESİ" if parca_T >= 550.0 else "FERRİT / MİKROYAPI")
            ekran.blit(font_f1_baslik.render("ÖSTENİT & FAZ", True, (138, 212, 236)), (ox0, oy))
            oy += 22
            oy = metin_satirla_ciz(ekran, ostenit_durum, font_f1_normal, (250, 204, 72) if parca_T >= 723.0 else (168, 214, 178), ox0, oy, sol_sutun_w - 24, 18, ostenit_rect.bottom - 10)
            oy = metin_satirla_ciz(ekran, f"Sıcaklık: {parca_T:.0f} °C / {isl['hedef_T']} °C", font_f1_kucuk, (238, 216, 134), ox0, oy, sol_sutun_w - 24, 17, ostenit_rect.bottom - 10)
            oy = metin_satirla_ciz(ekran, f"Yapı: {isl['mikroyapi']}", font_f1_kucuk, (212, 224, 232), ox0, oy, sol_sutun_w - 24, 17, ostenit_rect.bottom - 10)
            metin_satirla_ciz(ekran, f"Parça: {SEKILLER[sekil_idx]} ({c_kod})", font_f1_kucuk, (186, 214, 194), ox0, oy, sol_sutun_w - 24, 17, ostenit_rect.bottom - 10)

            secili_rect = pygame.Rect(ana_x, ana_y + ust_kutu_h + 8, sol_sutun_w, alt_kutu_h)
            panel_ciz(ekran, secili_rect, 236, (236, 134, 86))
            sx0, sy = secili_rect.x + 12, secili_rect.y + 8
            ekran.blit(font_f1_baslik.render("SEÇİLİ İŞLEM", True, (236, 134, 86)), (sx0, sy))
            sy += 20
            sy = metin_satirla_ciz(ekran, f"{isl['ad']} ({isl['hedef_T']} °C) — {ort['ad']}", font_f1_normal, (242, 246, 250), sx0, sy, sol_sutun_w - 24, 17, secili_rect.bottom - 38)
            h_is, h_bk, h_sg = hedef_isitma_suresi(), hedef_bekleme_suresi(), hedef_soguma_suresi(ort)
            sy = metin_satirla_ciz(ekran, f"Isıtma: {isitma_gecen:.1f} / {h_is:.1f} s", font_sure_buyuk, (250, 186, 92), sx0, sy, sol_sutun_w - 24, 18, secili_rect.bottom - 36)
            sy = metin_satirla_ciz(ekran, f"Bekletme: {bekleme_gecen:.1f} / {h_bk:.1f} s", font_sure_buyuk, (250, 224, 96), sx0, sy, sol_sutun_w - 24, 18, secili_rect.bottom - 36)
            sy = metin_satirla_ciz(ekran, f"Soğutma: {soguma_gecen:.1f} / {h_sg:.1f} s", font_sure_buyuk, (138, 212, 244), sx0, sy, sol_sutun_w - 24, 18, secili_rect.bottom - 32)
            sy += 2
            if sy + 24 <= secili_rect.bottom - 6:
                cubuk_ciz(ekran, sx0, sy, sol_sutun_w - 24, 7, isitma_gecen / max(0.5, h_is), (218, 134, 86))
                cubuk_ciz(ekran, sx0, sy + 9, sol_sutun_w - 24, 7, bekleme_gecen / max(0.5, h_bk), (236, 198, 72))
                cubuk_ciz(ekran, sx0, sy + 18, sol_sutun_w - 24, 7, soguma_gecen / max(0.5, h_sg), (138, 186, 212))

            adim_w = ana_w - sol_sutun_w - 8
            adim_rect = pygame.Rect(ana_x + sol_sutun_w + 8, ana_y, adim_w, ana_h - aciklama_h - 8)
            panel_ciz(ekran, adim_rect, 234, (250, 204, 72))
            ax0, ay = adim_rect.x + 12, adim_rect.y + 10
            muh_etiket, muh_renk = muhendislik_durumu()
            ekran.blit(font_f1_baslik.render("İŞLEM ADIMLARI", True, (250, 204, 72)), (ax0, ay))
            ay += 21
            ay = metin_satirla_ciz(ekran, muh_etiket, font_f1_kucuk, muh_renk, ax0, ay, adim_w - 24, 17, adim_rect.bottom - 10)
            ay += 4
            for idx_a, am in enumerate(isl["asamalar"]):
                ay = metin_satirla_ciz(ekran, am, font_f1_kucuk, (128, 204, 148) if idx_a < aktif_asama_indeksi() else (226, 232, 238), ax0, ay, adim_w - 24, 17, adim_rect.bottom - 10)
                ay += 3

            acik_rect = pygame.Rect(ana_x, ana_y + ana_h - aciklama_h, ana_w, aciklama_h)
            panel_ciz(ekran, acik_rect, 236, (118, 204, 138))
            acx0, acy = acik_rect.x + 14, acik_rect.y + 8
            ekran.blit(font_f1_baslik.render("AÇIKLAMALAR", True, (118, 204, 138)), (acx0, acy))
            acy += 20
            acy = metin_satirla_ciz(ekran, f"{c_kod} ({c_cr}): {c_tur}", font_f1_kucuk, (238, 216, 134), acx0, acy, ana_w - 28, 16, acik_rect.bottom - 8)
            acy = metin_satirla_ciz(ekran, f"Soğutma Notu: {ort['not']} | {isl['uygun_not']}", font_f1_kucuk, (212, 224, 232), acx0, acy, ana_w - 28, 16, acik_rect.bottom - 8)
            metin_satirla_ciz(ekran, f"Dikkat: {isl['uygunsuz_not']}", font_f1_kucuk, (228, 184, 72), acx0, acy, ana_w - 28, 16, acik_rect.bottom - 8)

        if pdf_ekrani_acik:
            pdf_bilgi_ekrani_ciz()
        if odul_ekrani_acik:
            gosterisli_odul_ekrani_ciz()

        alt_rect = pygame.Rect(14, fps_h - 50, fps_w - 28, 38)
        panel_ciz(ekran, alt_rect, 228, (72, 78, 86))
        metin_satirla_ciz(ekran, "[WASD] Yürü | [V] Görev Başlat | [C] 2B İstasyon/T-t | [E] İstasyon | [G] Şekil | [B] İSG | [M] Ses | [F] TPS/FPS | [F1] Panel | [Q] Çıkış", font_kucuk, (176, 190, 204), 26, fps_h - 38, fps_w - 52, 16, alt_rect.bottom - 4)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()