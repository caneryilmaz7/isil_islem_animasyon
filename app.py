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
        "riskli": ["Sıvı Tuz Banyosu"],
        "mikroyapi": "Martenzit (Yüksek sertlik)",
        "asamalar": [
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~860 °C'ye ısıt (süre dolunca durur)",
            "3. Bekletme Tezgâhında sıcaklığı eşitle",
            "4. Uygun ortamda (Tuzlu Su/Yağ) hızla soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Östenitleme sıcaklığına çıkılır; karbon çözünür.",
        "bekleme_bilgi": "Kesit içi-dışı sıcaklığı eşitlenir.",
        "soguma_bilgi": "Hızlı soğuma ile martenzit oluşur.",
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
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~870 °C'ye ısıt",
            "3. Bekletme Tezgâhında homojenleştir",
            "4. Durgun Hava Tezgâhında soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Ac3/Acm üstüne çıkılarak tane ve karbür ağı çözülür.",
        "bekleme_bilgi": "Sıcaklık kesitte homojenleşir.",
        "soguma_bilgi": "Durgun havada ince perlit oluşur.",
        "uygun_not": "Homojen tane yapısı ve dengeli dayanım sağlanır.",
        "uygunsuz_not": "Suda çatlama riski; fırında kaba tane oluşur.",
    },
    {
        "ad": "Menevişleme",
        "hedef_T": 420,
        "isitma_baz": 8.0,
        "bekleme_baz": 12.0,
        "ideal": ["Durgun Hava", "Yağ Banyosu"],
        "riskli": ["Fırın İçinde Soğutma"],
        "mikroyapi": "Meneviş Martenziti (Tokluk artışı)",
        "asamalar": [
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~420 °C'ye ısıt",
            "3. Bekletme Tezgâhında gerilmeyi rahatlat",
            "4. Durgun Hava veya Yağ Banyosunda soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Ac1 altında kontrollü yeniden ısıtma yapılır.",
        "bekleme_bilgi": "İç gerilmeler azalır, fazla karbon çökelir.",
        "soguma_bilgi": "Uygun ortamda soğutularak tokluk kazandırılır.",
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
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~760 °C'ye ısıt",
            "3. Bekletme Tezgâhında karbür irileşmesini bekle",
            "4. Fırın İçinde Soğutma ile yavaş soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Ac1 civarına ısıtılarak difüzyon hazırlanır.",
        "bekleme_bilgi": "Uzun bekletme ile karbür irileşmesi desteklenir.",
        "soguma_bilgi": "Fırında çok yavaş soğutularak sertlik düşürülür.",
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
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~700 °C'ye ısıt",
            "3. Bekletme Tezgâhında uzun süre beklet",
            "4. Fırın İçinde Soğutma ile yavaş soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Ac1 civarında dengeli ısıtma yapılır.",
        "bekleme_bilgi": "Karbürler küresel forma dönüşür.",
        "soguma_bilgi": "Yavaş soğuma ile küresel karbür korunur.",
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
            "1. Malzeme Tezgâhından çeliği [E] ile al",
            "2. Isıtma Fırınında ~580 °C'ye ısıt",
            "3. Bekletme Tezgâhında iç gerilmeleri azalt",
            "4. Fırın veya Durgun Havada kontrollü soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Faz dönüşümü olmadan kademeli ısıtılır.",
        "bekleme_bilgi": "Kalıntı gerilmeler gevşetilir.",
        "soguma_bilgi": "Kontrollü soğutma ile yeni gerilme önlenir.",
        "uygun_not": "Boyutsal kararlılık korunur.",
        "uygunsuz_not": "Ani soğuma yeni ısıl gerilme doğurabilir.",
    },
    {
        "ad": "Martemperleme",
        "hedef_T": 860,
        "isitma_baz": 11.5,
        "bekleme_baz": 16.0,
        "ideal": ["Sıvı Tuz Banyosu"],
        "riskli": ["Yağ Banyosu"],
        "mikroyapi": "Martenzit (Düşük çarpılma)",
        "asamalar": [
            "1. Malzeme Tezgâhından çeliği al",
            "2. Isıtma Fırınında ~860 °C'ye ısıt",
            "3. Bekletme Tezgâhında sıcaklığı eşitle",
            "4. Sıvı Tuz Banyosunda kademeli soğut",
            "5. 5. Bitmiş Ürün Rafına yerleştir",
        ],
        "isitma_bilgi": "Östenitleme sıcaklığına ısıtılır.",
        "bekleme_bilgi": "Östenit kesitte homojen hale getirilir.",
        "soguma_bilgi": "Sıcak tuz banyosunda sıcaklık eşitlenip soğutulur.",
        "uygun_not": "Çarpılma ve çatlama riski azalır.",
        "uygunsuz_not": "Doğrudan sert şokta çarpılma artar.",
    },
]

SOGUTMA_ORTAMLARI = [
    {"ad": "Tuzlu Su", "renk": (72, 108, 128), "sure_katsayi": 0.65, "not": "Çok hızlı; yüksek ısıl şok riski"},
    {"ad": "Soğuk Su", "renk": (58, 92, 114), "sure_katsayi": 1.00, "not": "Hızlı; standart su verme"},
    {"ad": "Yağ Banyosu", "renk": (132, 98, 42), "sure_katsayi": 1.85, "not": "Dengeli; düşük çarpılma"},
    {"ad": "Sıvı Tuz Banyosu", "renk": (126, 78, 96), "sure_katsayi": 2.30, "not": "Banyo soğutması; martemperleme"},
    {"ad": "Durgun Hava", "renk": (96, 102, 110), "sure_katsayi": 4.20, "not": "Sakin hava; normalizasyon/meneviş"},
    {"ad": "Fırın İçinde Soğutma", "renk": (138, 76, 44), "sure_katsayi": 9.50, "not": "Çok yavaş; yumuşatma/küreselleştirme"},
]

CELIKLER = [
    ("C45", "Mil, dişli ve makine elemanlarında yaygın imalat/ıslah çeliği."),
    ("42CrMo4", "Yüksek dayanım ve tokluk isteyen ağır makine parçaları."),
    ("100Cr6", "Yüksek sertlik ve aşınma direnci isteyen rulman çeliği."),
    ("X210Cr12", "Soğuk iş takımları ve kesme kalıpları çeliği."),
    ("16MnCr5", "Sert yüzey ve tok çekirdek gerektiren sementasyon çeliği."),
]

SEKILLER = ["Ham Blok", "Mil Taslağı", "Dişli Taslağı", "Lama", "Kama"]

KESITLER = [
    ("İnce (20 mm)", 0.85),
    ("Orta (50 mm)", 1.00),
    ("Kalın (100 mm)", 1.30),
]

ZAMAN_OLCEKLERI = [1.0, 5.0, 15.0]

ODA_X_MIN, ODA_X_MAX = -8.0, 8.0
ODA_Y_MIN, ODA_Y_MAX = -7.0, 7.0

EKIPMANLAR = [
    {"id": "tezgah", "ad": "1. Malzeme Tezgâhı", "aciklama": "[E] ile al/bırak; seçili ham malzeme buradan alınır.", "tip": "masa", "x": -5.6, "y": 4.4, "w": 1.65, "d": 0.95, "h": 0.84, "renk": (92, 99, 108), "ortam_idx": None},
    {"id": "firin", "ad": "2. Isıtma Fırını", "aciklama": "[E] ile koy/al; süre dolunca ısıtma süresinin sayımı durur.", "tip": "firin", "x": -2.8, "y": 4.5, "w": 1.75, "d": 1.15, "h": 1.42, "renk": (122, 68, 46), "ortam_idx": None},
    {"id": "bekleme", "ad": "3. Bekletme Tezgâhı", "aciklama": "[E] ile koy/al; süre dolunca bekletme süresinin sayımı durur.", "tip": "bekleme", "x": 0.0, "y": 4.5, "w": 1.65, "d": 0.95, "h": 0.86, "renk": (78, 96, 86), "ortam_idx": None},
    {"id": "sekil", "ad": "4. Şekil Verme Tezgâhı", "aciklama": "[E] ile koy/al | Tezgâhtaki parçada [G] ile şekil değiştir.", "tip": "sekil", "x": 2.9, "y": 4.4, "w": 1.65, "d": 1.05, "h": 1.05, "renk": (86, 92, 102), "ortam_idx": None},
    {"id": "raf", "ad": "5. Bitmiş Ürün Rafı", "aciklama": "[E] ile işlenen parçayı rafa bırak (rafta kalır).", "tip": "raf", "x": 5.8, "y": 4.3, "w": 1.65, "d": 0.95, "h": 0.90, "renk": (84, 96, 110), "ortam_idx": None},
    {"id": "sog_0", "ad": "Tuzlu Su Tankı", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "tank", "x": -6.0, "y": -2.6, "w": 1.50, "d": 1.25, "h": 0.74, "renk": (72, 108, 128), "ortam_idx": 0},
    {"id": "sog_1", "ad": "Soğuk Su Tankı", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "tank", "x": -3.6, "y": -2.6, "w": 1.50, "d": 1.25, "h": 0.74, "renk": (58, 92, 114), "ortam_idx": 1},
    {"id": "sog_2", "ad": "Yağ Banyosu Tankı", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "tank", "x": -1.2, "y": -2.6, "w": 1.50, "d": 1.25, "h": 0.74, "renk": (132, 98, 42), "ortam_idx": 2},
    {"id": "sog_3", "ad": "Sıvı Tuz Banyosu", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "tank", "x": 1.2, "y": -2.6, "w": 1.50, "d": 1.25, "h": 0.74, "renk": (126, 78, 96), "ortam_idx": 3},
    {"id": "sog_4", "ad": "Durgun Hava Tezgâhı", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "masa", "x": 3.6, "y": -2.6, "w": 1.50, "d": 1.15, "h": 0.84, "renk": (96, 102, 110), "ortam_idx": 4},
    {"id": "sog_5", "ad": "Fırın İçinde Soğutma", "aciklama": "[E] ile soğutmaya koy/al.", "tip": "firin", "x": 6.0, "y": -2.6, "w": 1.50, "d": 1.15, "h": 1.28, "renk": (138, 76, 44), "ortam_idx": 5},
]


def sicaklik_rengi(T):
    oran = float(np.clip((T - 25.0) / 900.0, 0.0, 1.0))
    r = int(128 + 120 * min(1.0, oran * 1.35))
    g = int(132 * (1.0 - oran) + 125 * (oran ** 1.8))
    b = int(138 * (1.0 - oran) + 22 * (oran ** 2.3))
    return (int(np.clip(r, 0, 255)), int(np.clip(g, 0, 255)), int(np.clip(b, 0, 255)))


def golgele(renk, mesafe):
    f = float(np.clip(1.0 / (1.0 + mesafe * 0.08), 0.36, 1.0))
    return (int(renk[0] * f), int(renk[1] * f), int(renk[2] * f))


def carpisma_var_mi(nx, ny, yaricap=0.35):
    if nx - yaricap < ODA_X_MIN + 0.25 or nx + yaricap > ODA_X_MAX - 0.25:
        return True
    if ny - yaricap < ODA_Y_MIN + 0.25 or ny + yaricap > ODA_Y_MAX - 0.25:
        return True
    for eq in EKIPMANLAR:
        hx = eq["w"] * 0.5 + yaricap
        hy = eq["d"] * 0.5 + yaricap
        if abs(nx - eq["x"]) < hx and abs(ny - eq["y"]) < hy:
            return True
    return False


def panel_ciz(ekran, rect, alfa=215, kenar_renk=(120, 132, 146)):
    yuzey = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    yuzey.fill((22, 26, 31, alfa))
    ekran.blit(yuzey, rect.topleft)
    pygame.draw.rect(ekran, kenar_renk, rect, 2, border_radius=6)


def cubuk_ciz(ekran, x, y, w, h, oran, dolgu_renk):
    oran = float(np.clip(oran, 0.0, 1.0))
    pygame.draw.rect(ekran, (44, 50, 58), (x, y, w, h), border_radius=3)
    if oran > 0.0:
        pygame.draw.rect(ekran, dolgu_renk, (x, y, int(w * oran), h), border_radius=3)
    pygame.draw.rect(ekran, (112, 120, 130), (x, y, w, h), 1, border_radius=3)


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
    info = pygame.display.Info()
    tam_w, tam_h = info.current_w, info.current_h
    pencere_w, pencere_h = 1366, 768
    tam_ekran = False

    ekran = pygame.display.set_mode((pencere_w, pencere_h), pygame.RESIZABLE)
    fps_w, fps_h = ekran.get_size()
    pygame.display.set_caption("360° Isıl İşlem ve Şekil Verme Fabrikası ([F] Tam Ekran)")
    saat = pygame.time.Clock()

    fare_kilitli = True
    pygame.event.set_grab(True)
    pygame.mouse.set_visible(False)
    pygame.mouse.get_rel()
    pygame.mouse.set_pos(fps_w // 2, fps_h // 2)

    font_baslik = pygame.font.SysFont("segoeui", 17, bold=True)
    font_normal = pygame.font.SysFont("segoeui", 15)
    font_kucuk = pygame.font.SysFont("segoeui", 13)

    px, py = 0.0, 0.8
    yaw = math.pi / 2.0
    pitch = 0.0
    fov = math.pi / 2.35
    odak = (fps_w * 0.5) / math.tan(fov * 0.5)
    goz_yuk = 1.58
    near_z = 0.12

    celik_idx = 0
    islem_idx = 0
    ortam_idx = 0
    kesit_idx = 1
    sekil_idx = 0
    zaman_idx = 1
    simulasyon_aktif = True
    puan = 0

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
    firin_hedef_bildirildi = False

    mesaj = "Seçili çelik (C45) Malzeme Tezgâhında. [E] ile al, istasyonlara koyup kendin taşı! [F] Tam Ekran."

    def ekran_modunu_guncelle(yeni_tam_ekran):
        nonlocal tam_ekran, ekran, fps_w, fps_h, odak
        tam_ekran = yeni_tam_ekran
        if tam_ekran:
            ekran = pygame.display.set_mode((tam_w, tam_h), pygame.FULLSCREEN)
        else:
            ekran = pygame.display.set_mode((pencere_w, pencere_h), pygame.RESIZABLE)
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
            return "UYARI: ISITILMADAN SOĞUTMA", (218, 98, 98), "Önce fırında ısıtma yapılmadan soğutma başlatıldı."
        if ort["ad"] in isl["ideal"]:
            if kesit_idx == 2 and ort["ad"] in ("Tuzlu Su", "Soğuk Su"):
                return "DİKKAT: ÇARPILMA RİSKİ", (224, 178, 64), "Kalın kesitte hızlı soğuma çarpılma/çatlama riski doğurur."
            return "UYGUN MÜHENDİSLİK", (105, 196, 128), isl["uygun_not"]
        if ort["ad"] in isl["riskli"]:
            return "RİSKLİ / SINIRDA", (224, 178, 64), ort["not"]
        return "UYGUN DEĞİL", (218, 98, 98), isl["uygunsuz_not"]

    def yakin_ekipman():
        en_yakin = None
        en_kucuk_d = 2.45
        for eq in EKIPMANLAR:
            d = math.hypot(eq["x"] - px, eq["y"] - py)
            if d < en_kucuk_d:
                en_kucuk_d = d
                en_yakin = eq
        return en_yakin

    def degerlendir(ort):
        nonlocal puan, mesaj
        isl = aktif_islem()
        if ort["ad"] in isl["ideal"]:
            puan += 50
            mesaj = f"UYGUN SOĞUTMA (+50 puan)! Soğuma süresi durdu; [E] ile alıp tezgâha veya rafa taşı."
        elif ort["ad"] in isl["riskli"]:
            puan += 15
            mesaj = f"RİSKLİ SOĞUTMA (+15 puan). Soğuma süresi durdu; [E] ile alıp tezgâha veya rafa taşı."
        else:
            puan = max(0, puan - 30)
            mesaj = f"UYGUN DEĞİL (-30 puan)! {isl['uygunsuz_not']} Soğuma süresi durdu; [E] ile al."

    def etkilesim():
        nonlocal parca_konum, parca_T, ortam_idx, sekil_idx, mesaj
        nonlocal isitma_gecen, bekleme_gecen, soguma_gecen, son_isitma_sure
        nonlocal isitma_tamam, bekleme_tamam, soguma_tamam, firin_hedef_bildirildi

        eq = yakin_ekipman()
        isl = aktif_islem()
        if not eq:
            mesaj = "Etkileşim için bir istasyona yaklaş."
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
                firin_hedef_bildirildi = False
                mesaj = f"Parça fırına kondu; ısıtma başladı (25 °C -> {isl['hedef_T']} °C)."
            elif eid == "bekleme":
                parca_konum = "bekleme"
                bekleme_gecen = 0.0
                bekleme_tamam = False
                mesaj = "Parça Bekletme Tezgâhına kondu; sıcaklık homojenleşiyor."
            elif eid == "sekil":
                parca_konum = "sekil"
                mesaj = f"Parça Şekil Verme Tezgâhına kondu! Şeklini değiştirmek için [G], geri almak için [E] bas."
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
                mesaj = f"Parça 5. Bitmiş Ürün Rafına yerleştirildi ve rafta kaldı! Tezgâhta yeni {CELIKLER[celik_idx][0]} hazır."
            elif eq["ortam_idx"] is not None:
                ortam_idx = eq["ortam_idx"]
                ort = aktif_ortam()
                parca_konum = "tank"
                soguma_gecen = 0.0
                soguma_tamam = False
                mesaj = f"Parça {ort['ad']} istasyonuna kondu; soğutma başladı."
        else:
            if eid == "tezgah" and parca_konum == "tezgah":
                parca_konum = "elde"
                mesaj = f"{CELIKLER[celik_idx][0]} iki elinle alındı! İstediğin istasyona götürüp [E] ile bırak."
            elif eid == "firin" and parca_konum == "firin":
                if isitma_gecen > 0.0:
                    son_isitma_sure = round(isitma_gecen, 1)
                parca_konum = "elde"
                mesaj = f"Parça fırından [E] ile alındı ({son_isitma_sure:.1f} sn ısıtıldı, {parca_T:.0f} °C)."
            elif eid == "bekleme" and parca_konum == "bekleme":
                parca_konum = "elde"
                mesaj = f"Parça bekleme tezgâhından [E] ile alındı ({parca_T:.0f} °C). Diğer adımlara geçirebilirsin."
            elif eid == "sekil" and parca_konum == "sekil":
                parca_konum = "elde"
                mesaj = f"{SEKILLER[sekil_idx]} şeklindeki parça tezgâhtan [E] ile alındı; diğer adımlara geçirebilirsin."
            elif eq["ortam_idx"] is not None and parca_konum == "tank":
                parca_konum = "elde"
                mesaj = f"Parça soğutma istasyonundan [E] ile alındı ({parca_T:.0f} °C)."
            elif eid == "raf":
                mesaj = f"Bitmiş Ürün Rafında {len(raftaki_parcalar)} adet parça duruyor."
            else:
                mesaj = f"{eq['ad']} hazır. Sıcaklık: {parca_T:.0f} °C."

    def sekil_degistir_tezgah():
        nonlocal sekil_idx, mesaj
        eq = yakin_ekipman()
        if eq and eq["id"] == "sekil" and parca_konum == "sekil":
            sekil_idx = (sekil_idx + 1) % len(SEKILLER)
            mesaj = f"[G] ile şekil değiştirildi -> {SEKILLER[sekil_idx]}. Eline almak için [E] bas."
        else:
            mesaj = "Şekil değiştirmek için parçayı 4. Şekil Verme Tezgâhına [E] ile koy ve tezgâhın yanında [G] bas."

    def dunyadan_kameraya(wx, wy, wz, cos_p, sin_p):
        dx = wx - px
        dy = wy - py
        dz = wz - goz_yuk

        fx, fy = math.cos(yaw), math.sin(yaw)
        rx, ry = math.sin(yaw), -math.cos(yaw)

        cam_x = dx * rx + dy * ry
        fwd = dx * fx + dy * fy

        cam_y = fwd * cos_p + dz * sin_p
        cam_z = -fwd * sin_p + dz * cos_p
        return (cam_x, cam_y, cam_z)

    def kamera_noktasi(cam_x, cam_y, cam_z):
        if cam_y <= near_z:
            return None
        sx = fps_w * 0.5 + (cam_x / cam_y) * odak
        sy = fps_h * 0.5 - (cam_z / cam_y) * odak
        return (sx, sy)

    def kirpilmis_cokgen_ciz(noktalar_3d, renk, cos_p, sin_p, kenar_renk=None, kalinlik=1):
        cam_pts = [dunyadan_kameraya(p[0], p[1], p[2], cos_p, sin_p) for p in noktalar_3d]
        clipped = []
        n = len(cam_pts)
        for i in range(n):
            a = cam_pts[i]
            b = cam_pts[(i + 1) % n]
            a_in = a[1] >= near_z
            b_in = b[1] >= near_z
            if a_in and b_in:
                clipped.append(b)
            elif a_in and not b_in:
                t = (near_z - a[1]) / (b[1] - a[1])
                clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
            elif not a_in and b_in:
                t = (near_z - a[1]) / (b[1] - a[1])
                clipped.append((a[0] + t * (b[0] - a[0]), near_z, a[2] + t * (b[2] - a[2])))
                clipped.append(b)

        pts_2d = []
        for cx_c, cy_c, cz_c in clipped:
            pr = kamera_noktasi(cx_c, cy_c, cz_c)
            if pr is not None:
                pts_2d.append(pr)

        if len(pts_2d) >= 3:
            pygame.draw.polygon(ekran, renk, pts_2d)
            if kenar_renk:
                pygame.draw.polygon(ekran, kenar_renk, pts_2d, kalinlik)

    def parca_kutu_ciz(cx_w, cy_w, z0, z1, w, d, renk_ust, renk_yan, mesafe, cos_p, sin_p):
        hx, hy = w * 0.5, d * 0.5
        a0, a1, a2, a3 = (cx_w - hx, cy_w - hy, z0), (cx_w + hx, cy_w - hy, z0), (cx_w + hx, cy_w + hy, z0), (cx_w - hx, cy_w + hy, z0)
        u0, u1, u2, u3 = (cx_w - hx, cy_w - hy, z1), (cx_w + hx, cy_w - hy, z1), (cx_w + hx, cy_w + hy, z1), (cx_w - hx, cy_w + hy, z1)
        y_col, u_col = golgele(renk_yan, mesafe), golgele(renk_ust, mesafe)
        for p1, p2, p3, p4 in [(a0, a1, u1, u0), (a1, a2, u2, u1), (a2, a3, u3, u2), (a3, a0, u0, u3)]:
            kirpilmis_cokgen_ciz([p1, p2, p3, p4], y_col, cos_p, sin_p, (38, 44, 52), 1)
        kirpilmis_cokgen_ciz([u0, u1, u2, u3], u_col, cos_p, sin_p, (165, 175, 188), 1)

    def cokgen_prizma_ciz(cx_w, cy_w, z_alt, h, ofsetler, T, cos_p, sin_p, olcek=1.0):
        mesafe = math.hypot(cx_w - px, cy_w - py)
        alt_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt) for ox, oy in ofsetler]
        ust_pts = [(cx_w + ox * olcek, cy_w + oy * olcek, z_alt + h * olcek) for ox, oy in ofsetler]
        u_col = golgele(sicaklik_rengi(T), mesafe)
        y_col = golgele((96, 102, 110), mesafe)
        n = len(ofsetler)
        for i in range(n):
            j = (i + 1) % n
            kirpilmis_cokgen_ciz([alt_pts[i], alt_pts[j], ust_pts[j], ust_pts[i]], y_col, cos_p, sin_p, (36, 42, 48), 1)
        kirpilmis_cokgen_ciz(ust_pts, u_col, cos_p, sin_p, (212, 218, 224), 2)

    def celik_parca_ciz(cx_w, cy_w, z_alt, T, sekil_adi, cos_p, sin_p, olcek=1.0):
        if sekil_adi == "Mil Taslağı":
            pts = [
                (-0.34, -0.07), (-0.15, -0.10), (0.15, -0.10), (0.34, -0.07),
                (0.34, 0.07), (0.15, 0.10), (-0.15, 0.10), (-0.34, 0.07),
            ]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.12, pts, T, cos_p, sin_p, olcek)
        elif sekil_adi == "Dişli Taslağı":
            pts = []
            for k in range(12):
                aci = (2.0 * math.pi * k) / 12.0
                r_ic = 0.15
                r_dis = 0.21 if k % 2 == 0 else 0.16
                pts.append((math.cos(aci) * r_ic, math.sin(aci) * r_ic))
                pts.append((math.cos(aci) * r_dis, math.sin(aci) * r_dis))
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.13, pts, T, cos_p, sin_p, olcek)
        elif sekil_adi == "Lama":
            pts = [(-0.36, -0.11), (0.36, -0.11), (0.36, 0.11), (-0.36, 0.11)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.07, pts, T, cos_p, sin_p, olcek)
        elif sekil_adi == "Kama":
            pts = [(-0.24, -0.09), (0.04, -0.09), (0.24, -0.05), (0.24, 0.05), (0.04, 0.09), (-0.24, 0.09)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.11, pts, T, cos_p, sin_p, olcek)
        else:
            pts = [(-0.20, -0.14), (0.20, -0.14), (0.20, 0.14), (-0.20, 0.14)]
            cokgen_prizma_ciz(cx_w, cy_w, z_alt, 0.16, pts, T, cos_p, sin_p, olcek)

    def ekipman_ciz_3d(eq, cos_p, sin_p):
        w, d, h = eq["w"], eq["d"], eq["h"]
        x, y = eq["x"], eq["y"]
        tip = eq["tip"]
        mesafe = math.hypot(x - px, y - py)

        if tip == "masa":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h - 0.08, 0.07, 0.07, (78, 84, 92), (56, 62, 68), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, eq["renk"], (62, 68, 76), mesafe, cos_p, sin_p)
            tabla_z = h
        elif tip == "firin":
            parca_kutu_ciz(x, y, 0.0, 0.35, w * 0.92, d * 0.92, (66, 72, 80), (48, 52, 58), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, 0.35, h, w, d, (122, 68, 46), (88, 48, 32), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, h, h + 0.08, w * 1.04, d * 1.04, (98, 104, 112), (64, 70, 76), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x + w * 0.25, y, h + 0.08, h + 0.42, 0.22, 0.22, (82, 88, 96), (56, 62, 68), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y - d * 0.51, 0.55, 1.05, w * 0.62, 0.06, (168, 72, 34), (112, 42, 20), mesafe, cos_p, sin_p)
            tabla_z = h + 0.08
        elif tip == "bekleme":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h - 0.08, 0.07, 0.07, (76, 86, 80), (54, 62, 58), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, h - 0.08, h, w, d, (78, 96, 86), (56, 70, 62), mesafe, cos_p, sin_p)
            tabla_z = h
        elif tip == "sekil":
            parca_kutu_ciz(x, y, 0.0, 0.72, w * 0.85, d * 0.85, (74, 80, 88), (52, 58, 64), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, 0.72, h, w * 0.55, d * 0.55, (104, 110, 118), (68, 74, 82), mesafe, cos_p, sin_p)
            tabla_z = h
        elif tip == "raf":
            for ox in (-w * 0.43, w * 0.43):
                for oy in (-d * 0.42, d * 0.42):
                    parca_kutu_ciz(x + ox, y + oy, 0.0, h + 0.65, 0.07, 0.07, (84, 92, 100), (58, 64, 70), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, 0.35, 0.41, w, d, (92, 98, 106), (62, 68, 74), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, h - 0.06, h, w, d, (84, 96, 110), (58, 68, 78), mesafe, cos_p, sin_p)
            tabla_z = h + 0.65
        else:
            dk = 0.09
            parca_kutu_ciz(x, y, 0.0, 0.10, w, d, (68, 74, 82), (48, 52, 58), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y, 0.10, h * 0.74, w - dk * 2, d - dk * 2, eq["renk"], golgele(eq["renk"], 1.5), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y - d * 0.5 + dk * 0.5, 0.10, h, w, dk, (96, 102, 110), (64, 70, 76), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x, y + d * 0.5 - dk * 0.5, 0.10, h, w, dk, (96, 102, 110), (64, 70, 76), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x - w * 0.5 + dk * 0.5, y, 0.10, h, dk, d - dk * 2, (96, 102, 110), (64, 70, 76), mesafe, cos_p, sin_p)
            parca_kutu_ciz(x + w * 0.5 - dk * 0.5, y, 0.10, h, dk, d - dk * 2, (96, 102, 110), (64, 70, 76), mesafe, cos_p, sin_p)
            tabla_z = h

        if eq["id"] == "tezgah" and parca_konum == "tezgah":
            celik_parca_ciz(x, y, h, parca_T, SEKILLER[sekil_idx], cos_p, sin_p)

        parca_burada = (
            (eq["id"] == "firin" and parca_konum == "firin")
            or (eq["id"] == "bekleme" and parca_konum == "bekleme")
            or (eq["id"] == "sekil" and parca_konum == "sekil")
            or (eq["ortam_idx"] == ortam_idx and parca_konum == "tank")
        )
        if parca_burada:
            z_k = h * 0.74 if tip == "tank" else h
            celik_parca_ciz(x, y, z_k, parca_T, SEKILLER[sekil_idx], cos_p, sin_p)

        if eq["id"] == "raf" and raftaki_parcalar:
            for idx_r, rp in enumerate(raftaki_parcalar[-6:]):
                of_x = -0.45 + (idx_r % 3) * 0.45
                of_y = -0.15 + (idx_r // 3) * 0.30
                celik_parca_ciz(x + of_x, y + of_y, h, rp["T"], rp["sekil"], cos_p, sin_p, olcek=0.65)

        c_pt = dunyadan_kameraya(x, y, tabla_z + 0.28, cos_p, sin_p)
        pr = kamera_noktasi(*c_pt) if c_pt else None
        if pr and mesafe < 15.0:
            sx, sy = pr
            if -140 < sx < fps_w + 140 and -40 < sy < fps_h + 40:
                yazi = font_kucuk.render(eq["ad"], True, (226, 212, 152))
                ekran.blit(yazi, (int(sx) - yazi.get_width() // 2, int(sy)))

    def iki_eli_ve_parcayi_ciz(fps_h, sag_panel_sol_x):
        merkez_x = (sag_panel_sol_x - 20) // 2
        taban_y = fps_h - 86
        k_renk = sicaklik_rengi(parca_T)
        sekil_adi = SEKILLER[sekil_idx]

        if sekil_adi == "Mil Taslağı":
            pygame.draw.rect(ekran, k_renk, (merkez_x - 76, taban_y - 44, 152, 28), border_radius=10)
            pygame.draw.rect(ekran, (212, 218, 224), (merkez_x - 76, taban_y - 44, 152, 28), 2, border_radius=10)
        elif sekil_adi == "Dişli Taslağı":
            pygame.draw.circle(ekran, k_renk, (merkez_x, taban_y - 30), 34)
            pygame.draw.circle(ekran, (212, 218, 224), (merkez_x, taban_y - 30), 34, 2)
            pygame.draw.circle(ekran, (28, 32, 38), (merkez_x, taban_y - 30), 12)
        elif sekil_adi == "Lama":
            pygame.draw.rect(ekran, k_renk, (merkez_x - 82, taban_y - 38, 164, 18))
            pygame.draw.rect(ekran, (212, 218, 224), (merkez_x - 82, taban_y - 38, 164, 18), 2)
        elif sekil_adi == "Kama":
            pts = [(merkez_x - 62, taban_y - 14), (merkez_x + 62, taban_y - 14), (merkez_x + 62, taban_y - 48)]
            pygame.draw.polygon(ekran, k_renk, pts)
            pygame.draw.polygon(ekran, (212, 218, 224), pts, 2)
        else:
            pygame.draw.rect(ekran, k_renk, (merkez_x - 48, taban_y - 48, 96, 38), border_radius=6)
            pygame.draw.rect(ekran, (212, 218, 224), (merkez_x - 48, taban_y - 48, 96, 38), 2, border_radius=6)

        sol_kol = [(merkez_x - 245, fps_h - 46), (merkez_x - 115, taban_y - 36), (merkez_x - 92, taban_y - 8), (merkez_x - 175, fps_h - 46)]
        pygame.draw.polygon(ekran, (64, 72, 82), sol_kol)
        pygame.draw.ellipse(ekran, (214, 168, 140), (merkez_x - 126, taban_y - 44, 54, 40))
        pygame.draw.ellipse(ekran, (36, 42, 48), (merkez_x - 126, taban_y - 44, 54, 40), 2)

        sag_kol = [(merkez_x + 245, fps_h - 46), (merkez_x + 115, taban_y - 36), (merkez_x + 92, taban_y - 8), (merkez_x + 175, fps_h - 46)]
        pygame.draw.polygon(ekran, (64, 72, 82), sag_kol)
        pygame.draw.ellipse(ekran, (214, 168, 140), (merkez_x + 72, taban_y - 44, 54, 40))
        pygame.draw.ellipse(ekran, (36, 42, 48), (merkez_x + 72, taban_y - 44, 54, 40), 2)

    def crosshair_hedefi(cos_p, sin_p):
        fx, fy = math.cos(yaw) * cos_p, math.sin(yaw) * cos_p
        fz = math.sin(pitch)
        en_iyi = None
        en_iyi_aci = 0.16
        for eq in EKIPMANLAR:
            vx = eq["x"] - px
            vy = eq["y"] - py
            vz = (eq["h"] * 0.65) - goz_yuk
            mes = math.sqrt(vx * vx + vy * vy + vz * vz)
            if mes < 0.2 or mes > 14.0:
                continue
            dot = (vx * fx + vy * fy + vz * fz) / mes
            dot = max(-1.0, min(1.0, dot))
            aci = math.acos(dot)
            if aci < en_iyi_aci:
                en_iyi_aci = aci
                en_iyi = (eq, mes)
        return en_iyi

    def duvar_segmentli_ciz(x1, y1, x2, y2, duvar_z, cos_p, sin_p):
        parca_sayisi = 8
        for s in range(parca_sayisi):
            t0 = s / parca_sayisi
            t1 = (s + 1) / parca_sayisi
            sx1, sy1 = x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0
            sx2, sy2 = x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1
            kirpilmis_cokgen_ciz([(sx1, sy1, 0.0), (sx2, sy2, 0.0), (sx2, sy2, duvar_z), (sx1, sy1, duvar_z)], (54, 60, 68), cos_p, sin_p, (76, 84, 94), 1)
            kirpilmis_cokgen_ciz([(sx1, sy1, duvar_z - 0.16), (sx2, sy2, duvar_z - 0.16), (sx2, sy2, duvar_z), (sx1, sy1, duvar_z)], (158, 124, 42), cos_p, sin_p, None, 0)

    calisiyor = True
    while calisiyor:
        dt = min(saat.tick(60) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                calisiyor = False
            elif event.type == pygame.VIDEORESIZE and not tam_ekran:
                pencere_w, pencere_h = max(900, event.w), max(600, event.h)
                ekran_modunu_guncelle(False)
            elif event.type == pygame.MOUSEMOTION and fare_kilitli:
                dx, dy = event.rel
                if abs(dx) > 0 or abs(dy) > 0:
                    yaw -= dx * 0.0036
                    pitch = float(np.clip(pitch - dy * 0.0036, -1.52, 1.52))
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    calisiyor = False
                elif event.key == pygame.K_f:
                    ekran_modunu_guncelle(not tam_ekran)
                    mesaj = "Tam ekran modu açıldı." if tam_ekran else "Pencereli moda geçildi."
                elif event.key == pygame.K_ESCAPE:
                    fare_kilitli = not fare_kilitli
                    pygame.event.set_grab(fare_kilitli)
                    pygame.mouse.set_visible(not fare_kilitli)
                    pygame.mouse.get_rel()
                    if fare_kilitli:
                        pygame.mouse.set_pos(fps_w // 2, fps_h // 2)
                elif event.key == pygame.K_e:
                    etkilesim()
                elif event.key == pygame.K_g:
                    sekil_degistir_tezgah()
                elif event.key == pygame.K_SPACE:
                    simulasyon_aktif = not simulasyon_aktif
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
                    firin_hedef_bildirildi = False
                    mesaj = "Aktif parça sıfırlandı ve Malzeme Tezgâhına kondu (raftaki parçalar korundu)."
                elif event.key == pygame.K_1:
                    celik_idx = (celik_idx + 1) % len(CELIKLER)
                    mesaj = f"[1] Çelik değişti: {CELIKLER[celik_idx][0]} — {CELIKLER[celik_idx][1]}"
                elif event.key == pygame.K_2:
                    islem_idx = (islem_idx + 1) % len(ISLEMLER)
                    y_isl = aktif_islem()
                    mesaj = f"[2] İşlem değişti: {y_isl['ad']} ({y_isl['hedef_T']} °C) | İdeal: {', '.join(y_isl['ideal'])}"
                elif event.key == pygame.K_3:
                    ortam_idx = (ortam_idx + 1) % len(SOGUTMA_ORTAMLARI)
                    y_ort = aktif_ortam()
                    mesaj = f"[3] Soğutma Ortamı değişti: {y_ort['ad']} — {y_ort['not']}"
                elif event.key == pygame.K_4:
                    kesit_idx = (kesit_idx + 1) % len(KESITLER)
                    mesaj = f"[4] Kesit değişti: {aktif_kesit()[0]}"
                elif event.key == pygame.K_t:
                    zaman_idx = (zaman_idx + 1) % len(ZAMAN_OLCEKLERI)
                    mesaj = f"[T] Süre hızı değişti: {ZAMAN_OLCEKLERI[zaman_idx]:.0f}x"

        # Tam 360° klavye dönüşü (sol/sağ ok ve isteğe bağlı J/L)
        tuslar = pygame.key.get_pressed()
        if tuslar[pygame.K_LEFT] or tuslar[pygame.K_j]:
            yaw += 3.0 * dt
        if tuslar[pygame.K_RIGHT] or tuslar[pygame.K_l]:
            yaw -= 3.0 * dt
        if tuslar[pygame.K_UP]:
            pitch = float(np.clip(pitch + 2.2 * dt, -1.52, 1.52))
        if tuslar[pygame.K_DOWN]:
            pitch = float(np.clip(pitch - 2.2 * dt, -1.52, 1.52))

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

        if ileri != 0.0 or yan != 0.0:
            hiz = 3.5 * dt
            fx, fy = math.cos(yaw), math.sin(yaw)
            rx, ry = math.sin(yaw), -math.cos(yaw)
            vx = (fx * ileri + rx * yan) * hiz
            vy = (fy * ileri + ry * yan) * hiz
            if not carpisma_var_mi(px + vx, py):
                px += vx
            if not carpisma_var_mi(px, py + vy):
                py += vy

        isl = aktif_islem()
        ort = aktif_ortam()
        z_olcek = ZAMAN_OLCEKLERI[zaman_idx]
        sim_dt = dt * z_olcek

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
                    if not firin_hedef_bildirildi:
                        firin_hedef_bildirildi = True
                    mesaj = f"Isıtma süresi durdu ({isitma_gecen:.1f} sn, {isl['hedef_T']} °C). [E] ile fırından al."
                else:
                    mesaj = f"Fırında ısınıyor: {parca_T:.0f}/{isl['hedef_T']} °C (%{yuzde}, {isitma_gecen:.1f} sn)"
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
                    mesaj = f"{ort['ad']} soğuyor: {parca_T:.0f} °C ({soguma_gecen:.1f} sn)"

        cos_p, sin_p = math.cos(pitch), math.sin(pitch)

        ekran.fill((24, 28, 34))
        ufuk_y = int(np.clip(fps_h * 0.5 + math.tan(pitch) * odak, 0, fps_h))
        pygame.draw.rect(ekran, (38, 43, 50), (0, ufuk_y, fps_w, fps_h - ufuk_y))

        for gx in range(-8, 9):
            c1 = dunyadan_kameraya(float(gx), float(ODA_Y_MIN), 0.0, cos_p, sin_p)
            c2 = dunyadan_kameraya(float(gx), float(ODA_Y_MAX), 0.0, cos_p, sin_p)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 58, 66), p1, p2, 1)
        for gy in range(-7, 8):
            c1 = dunyadan_kameraya(float(ODA_X_MIN), float(gy), 0.0, cos_p, sin_p)
            c2 = dunyadan_kameraya(float(ODA_X_MAX), float(gy), 0.0, cos_p, sin_p)
            if c1[1] > near_z and c2[1] > near_z:
                p1, p2 = kamera_noktasi(*c1), kamera_noktasi(*c2)
                if p1 and p2:
                    pygame.draw.line(ekran, (52, 58, 66), p1, p2, 1)

        duvar_z = 2.6
        koseler = [(ODA_X_MIN, ODA_Y_MIN), (ODA_X_MAX, ODA_Y_MIN), (ODA_X_MAX, ODA_Y_MAX), (ODA_X_MIN, ODA_Y_MAX)]
        for i in range(4):
            x1, y1 = koseler[i]
            x2, y2 = koseler[(i + 1) % 4]
            duvar_segmentli_ciz(x1, y1, x2, y2, duvar_z, cos_p, sin_p)

        for eq in sorted(EKIPMANLAR, key=lambda e: math.hypot(e["x"] - px, e["y"] - py), reverse=True):
            ekipman_ciz_3d(eq, cos_p, sin_p)

        cx, cy = fps_w // 2, fps_h // 2

        hedef = crosshair_hedefi(cos_p, sin_p)
        ch_renk = (128, 204, 148) if hedef else (226, 186, 76)
        pygame.draw.line(ekran, ch_renk, (cx - 12, cy), (cx + 12, cy), 2)
        pygame.draw.line(ekran, ch_renk, (cx, cy - 12), (cx, cy + 12), 2)

        if hedef:
            h_eq, h_mes = hedef
            h_rect = pygame.Rect(cx - 240, cy + 20, 480, 52)
            panel_ciz(ekran, h_rect, 220, (128, 204, 148))
            ekran.blit(font_normal.render(f"+ Hedef: {h_eq['ad']} ({h_mes:.1f} m)", True, (238, 216, 134)), (cx - 224, cy + 25))
            ekran.blit(font_kucuk.render(h_eq["aciklama"], True, (214, 220, 226)), (cx - 224, cy + 48))

        sag_w = 450
        sag_h = fps_h - 154
        sag_rect = pygame.Rect(fps_w - sag_w - 14, 94, sag_w, sag_h)

        if parca_konum == "elde":
            iki_eli_ve_parcayi_ciz(fps_h, sag_rect.left)

        yon_metni, yon_aci = yon_adi(yaw)
        ust_rect = pygame.Rect(14, 12, fps_w - 28, 74)
        panel_ciz(ekran, ust_rect, 220, (120, 132, 146))
        ekran.blit(
            font_baslik.render(
                f"[1] Çelik: {CELIKLER[celik_idx][0]}  |  [2] İşlem: {isl['ad']} ({isl['hedef_T']}°C)  |  [3] Soğutma: {ort['ad']}  |  [4] Kesit: {aktif_kesit()[0]}  |  [T] {z_olcek:.0f}x  |  Yön: {yon_metni} ({yon_aci}°)  |  Puan: {puan}",
                True, (232, 194, 96),
            ),
            (26, 18),
        )
        ekran.blit(font_normal.render(f"Durum: {mesaj}", True, (226, 232, 238)), (26, 48))

        panel_ciz(ekran, sag_rect, 220, (120, 132, 146))
        sx0 = sag_rect.x + 14
        ry = sag_rect.y + 8

        muh_etiket, muh_renk, muh_aciklama = muhendislik_durumu()
        ekran.blit(font_baslik.render(f"MÜHENDİSLİK: {muh_etiket}", True, muh_renk), (sx0, ry))
        ry += 20
        ekran.blit(font_kucuk.render(muh_aciklama[:56], True, (206, 212, 218)), (sx0, ry))
        ry += 17
        ekran.blit(font_kucuk.render(f"Mikroyapı: {isl['mikroyapi'][:48]}", True, (168, 214, 178)), (sx0, ry))
        ry += 20

        pygame.draw.line(ekran, (78, 86, 96), (sx0, ry), (sag_rect.right - 14, ry), 1)
        ry += 7
        ekran.blit(font_baslik.render(f"GEÇMESİ GEREKEN AŞAMALAR ({CELIKLER[celik_idx][0]} - {isl['ad']})", True, (232, 194, 96)), (sx0, ry))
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
                renk_a = (146, 154, 164)
                onek = "  "
            ekran.blit(font_kucuk.render(f"{onek}{adim_metin}", True, renk_a), (sx0, ry))
            ry += 17

        ry += 7
        pygame.draw.line(ekran, (78, 86, 96), (sx0, ry), (sag_rect.right - 14, ry), 1)
        ry += 7
        ekran.blit(font_baslik.render("ISITMA, BEKLETME & SOĞUMA SÜRELERİ", True, (128, 204, 148)), (sx0, ry))
        ry += 20
        ekran.blit(font_normal.render(f"Sıcaklık: {parca_T:.0f} °C  |  Şekil: {SEKILLER[sekil_idx]}", True, (238, 216, 134)), (sx0, ry))
        ry += 21

        hedef_is = max(0.5, hedef_isitma_suresi())
        is_durum_ek = " [DURDU]" if isitma_tamam else ""
        ekran.blit(font_kucuk.render(f"Isıtma  : {isitma_gecen:4.1f} / ~{hedef_isitma_suresi():4.1f} sn{is_durum_ek}", True, (218, 134, 86)), (sx0, ry))
        cubuk_ciz(ekran, sx0 + 225, ry + 2, 195, 11, isitma_gecen / hedef_is, (218, 134, 86))
        ry += 19

        hedef_bk = max(0.5, hedef_bekleme_suresi())
        bk_durum_ek = " [DURDU]" if bekleme_tamam else ""
        ekran.blit(font_kucuk.render(f"Bekletme: {bekleme_gecen:4.1f} / ~{hedef_bekleme_suresi():4.1f} sn{bk_durum_ek}", True, (128, 204, 148)), (sx0, ry))
        cubuk_ciz(ekran, sx0 + 225, ry + 2, 195, 11, bekleme_gecen / hedef_bk, (128, 204, 148))
        ry += 19

        hedef_sg = max(0.5, hedef_soguma_suresi(ort))
        sg_durum_ek = " [DURDU]" if soguma_tamam else ""
        ekran.blit(font_kucuk.render(f"Soğuma  : {soguma_gecen:4.1f} / ~{hedef_soguma_suresi(ort):4.1f} sn{sg_durum_ek}", True, (138, 186, 212)), (sx0, ry))
        cubuk_ciz(ekran, sx0 + 225, ry + 2, 195, 11, soguma_gecen / hedef_sg, (138, 186, 212))
        ry += 20

        ekran.blit(font_kucuk.render(f"Son Isıtma: {son_isitma_sure:4.1f} sn  |  Rafta: {len(raftaki_parcalar)} parça", True, (206, 212, 218)), (sx0, ry))
        if raftaki_parcalar:
            son_r = raftaki_parcalar[-1]
            ry += 17
            ekran.blit(font_kucuk.render(f"Son Raf Ürün: {son_r['celik']} - {son_r['sekil']} ({son_r['T']} °C)", True, (168, 214, 178)), (sx0, ry))

        alt_rect = pygame.Rect(14, fps_h - 50, fps_w - 28, 38)
        panel_ciz(ekran, alt_rect, 220, (78, 86, 96))
        ekran.blit(
            font_kucuk.render(
                "[WASD] Yürü | [Fare / ←→ / JL] 360° Dön | [E] Al/Bırak | [G] Şekil Değiştir | [1] Çelik | [2] İşlem | [3] Soğutma | [4] Kesit | [T] Hız | [F] Tam Ekran | [R] Sıfırla | [Q] Çıkış",
                True, (176, 190, 204),
            ),
            (26, fps_h - 38),
        )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()