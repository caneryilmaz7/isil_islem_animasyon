import math
import random
import numpy as np
import pygame

ISLEMLER = [
    {
        "ad": "Su Verme",
        "hedef_T": 900,
        "bekleme_sure": 4.5,
        "ideal": ["Tuzlu Su", "Yağ"],
        "riskli": ["Sıvı Tuz"],
        "neden": "Kritik soğuma hızı üstünde martenzit oluşur; karbon difüzyona vakit bulamaz.",
        "yanlis": "Fırın veya Hava gibi yavaş ortamda soğursa martenzit oluşmaz, sertlik düşük kalır.",
    },
    {
        "ad": "Normalizasyon",
        "hedef_T": 870,
        "bekleme_sure": 4.5,
        "ideal": ["Hava"],
        "riskli": ["Yağ", "Fırın"],
        "neden": "Sakin havada ince perlit ve homojen tane yapısı elde edilir; karbür ağı parçalanır.",
        "yanlis": "Suda soğursa çatlama/gevreklik riski artar; fırında taneler kaba kalır.",
    },
    {
        "ad": "Menevişleme",
        "hedef_T": 420,
        "bekleme_sure": 4.5,
        "ideal": ["Hava", "Yağ"],
        "riskli": ["Fırın"],
        "neden": "Ac1 altında (150-450 °C) iç gerilme ve gevrekliği azaltır, tokluğu artırır.",
        "yanlis": "Yavaş soğumada meneviş kırılganlığı görülebilir; fazla sıcaklık sertliği düşürür.",
    },
    {
        "ad": "Yumuşatma Tavı",
        "hedef_T": 850,
        "bekleme_sure": 6.0,
        "ideal": ["Fırın"],
        "riskli": ["Hava"],
        "neden": "Fırında çok yavaş soğuma difüzyona tam izin verir, sertliği düşürür.",
        "yanlis": "Su/yağda soğursa sertleşir ve çatlar/çarpılır; talaşlı işleme zorlaşır.",
    },
    {
        "ad": "Küreselleştirme",
        "hedef_T": 700,
        "bekleme_sure": 6.5,
        "ideal": ["Fırın"],
        "riskli": ["Hava"],
        "neden": "Ac1 civarında küresel karbürler oluşturarak sünekliği ve işlenebilirliği artırır.",
        "yanlis": "Hızlı soğumada küresel karbür yapısı oluşmaz, işlenebilirlik düşer.",
    },
    {
        "ad": "Gerilim Giderme",
        "hedef_T": 600,
        "bekleme_sure": 4.0,
        "ideal": ["Fırın", "Hava"],
        "riskli": ["Yağ"],
        "neden": "Faz dönüşümü olmadan (540-650 °C) kalıntı gerilmeleri güvenli biçimde azaltır.",
        "yanlis": "Suda ani soğutulursa ısıl şok ve çarpılma (DIN 17014) oluşabilir.",
    },
    {
        "ad": "Martemperleme",
        "hedef_T": 860,
        "bekleme_sure": 5.0,
        "ideal": ["Sıvı Tuz"],
        "riskli": ["Yağ"],
        "neden": "Ms üstü banyoda kesit sıcaklığını eşitler; büzülme ile martenzit genleşmesini ayırır.",
        "yanlis": "Doğrudan aşırı sert şokta kesit farkından çarpılma/çatlama riski doğar.",
    },
]

ORTAMLAR = [
    {"ad": "Tuzlu Su", "renk": (56, 189, 248), "hiz": 0.70, "temel_sure": 4.5, "not": "Çok hızlı; çatlama/çarpılma riski yüksek"},
    {"ad": "Yağ", "renk": (245, 158, 11), "hiz": 0.34, "temel_sure": 9.5, "not": "Dengeli soğuma; düşük çarpılma riski"},
    {"ad": "Sıvı Tuz", "renk": (232, 121, 249), "hiz": 0.25, "temel_sure": 13.0, "not": "Banyo soğutması; tuz kalıntısına dikkat"},
    {"ad": "Hava", "renk": (148, 163, 184), "hiz": 0.15, "temel_sure": 21.0, "not": "Sakin hava; normalizasyon / menevişleme"},
    {"ad": "Fırın", "renk": (251, 146, 60), "hiz": 0.06, "temel_sure": 44.0, "not": "Çok yavaş; yumuşatma / küreselleştirme"},
]

CELIKLER = [
    ("Ötektoid Altı (%C < 0.8)", "Ac3 + 40-60 °C üstü östenitleme; yumuşak bölge bırakma."),
    ("Ötektoid Üstü (%C > 0.8)", "Ac1 - Acm arası; karbür/sementit ağına dikkat."),
]

GOREVLER = [
    {"baslik": "Görev: Yüksek Sertlik", "hedef_islem": "Su Verme", "hedef_ortam": ["Tuzlu Su", "Yağ"], "puan": 100},
    {"baslik": "Görev: Talaşlı İşlemeye Yumuşat", "hedef_islem": "Yumuşatma Tavı", "hedef_ortam": ["Fırın"], "puan": 100},
    {"baslik": "Görev: Karbür Küreselleştir", "hedef_islem": "Küreselleştirme", "hedef_ortam": ["Fırın"], "puan": 120},
    {"baslik": "Görev: Tokluk Kazandır", "hedef_islem": "Menevişleme", "hedef_ortam": ["Hava", "Yağ"], "puan": 100},
    {"baslik": "Görev: Kademeli Çatlamasız Sertlik", "hedef_islem": "Martemperleme", "hedef_ortam": ["Sıvı Tuz"], "puan": 150},
]

# Fabrika haritası: '#' = duvar, '1' = tezgah, '2' = fırın, '3' = bekleme, '4' = danışma, '5..9' = soğutma istasyonları
HARITA = [
    "############",
    "#1..2..3..4#",
    "#..........#",
    "#..........#",
    "#5..6..7..8#",
    "#........9.#",
    "############",
]

ISTASYON_TIPLERI = {
    "1": ("tezgah", "1. MALZEME TEZGAHI", (71, 85, 105), None),
    "2": ("firin", "2. ISITMA FIRINI", (234, 88, 12), None),
    "3": ("bekleme", "3. BEKLETME TEZGAHI", (22, 163, 74), None),
    "4": ("danisma", "DANIŞMA KÖŞESİ", (14, 165, 233), None),
    "5": ("sogutma", "SOĞUTMA: TUZLU SU", (56, 189, 248), 0),
    "6": ("sogutma", "SOĞUTMA: YAĞ", (245, 158, 11), 1),
    "7": ("sogutma", "SOĞUTMA: SIVI TUZ", (232, 121, 249), 2),
    "8": ("sogutma", "SOĞUTMA: HAVA", (148, 163, 184), 3),
    "9": ("sogutma", "SOĞUTMA: FIRIN", (251, 146, 60), 4),
}


def sicaklik_rengi(T):
    oran = float(np.clip((T - 25.0) / 900.0, 0.0, 1.0))
    r = int(115 + 140 * min(1.0, oran * 1.4))
    g = int(120 * (1.0 - oran) + 165 * (oran ** 1.7))
    b = int(130 * (1.0 - oran) + 25 * (oran ** 2.2))
    return (np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255))


def duvar_mi(gx, gy):
    if gy < 0 or gy >= len(HARITA) or gx < 0 or gx >= len(HARITA[0]):
        return True
    return HARITA[gy][gx] != "."


def main():
    pygame.init()
    genislik, yukseklik = 1360, 820
    ekran = pygame.display.set_mode((genislik, yukseklik))
    pygame.display.set_caption("FPS Isıl İşlem Fabrika Oyunu — Birinci Şahıs Simülasyon")
    saat = pygame.time.Clock()

    pygame.event.set_grab(True)
    pygame.mouse.set_visible(False)

    font_baslik = pygame.font.SysFont("segoeui", 17, bold=True)
    font_normal = pygame.font.SysFont("segoeui", 14)
    font_kucuk = pygame.font.SysFont("segoeui", 12)

    # 3D FPS görünüm alanı (sol üst/orta geniş pencere)
    fps_w, fps_h = 940, 560
    fps_rect = pygame.Rect(20, 110, fps_w, fps_h)
    fps_surf = pygame.Surface((fps_w, fps_h))

    # Oyuncu FPS pozisyonu ve bakış açısı
    px, py = 5.5, 3.5
    aci = 0.0
    fov = math.pi / 3.0
    isik_sayisi = 235  # Performans için optimize ışın sayısı

    celik_idx = 0
    islem_idx = 0
    ortam_idx = 0
    soguma_carpan = 1.0
    simulasyon_aktif = True
    puan = 0
    gorev_idx = 0

    # 'tezgah', 'elde', 'isiniyor', 'beklemede', 'onay_bekliyor', 'soguyor', 'tamamlandi'
    kutuk_durum = "tezgah"
    kutuk_T = 25.0
    bekleme_sayac = 0.0
    soguma_gecen = 0.0
    son_soguma_sure = None
    son_ortam_adi = None
    mesaj = "Fabrikada yürü [WASD], etrafa bak [Fare/Oklar]. Tezgâha (1) gidip [E] ile kütüğü al."

    def aktif_islem():
        return ISLEMLER[islem_idx]

    def aktif_ortam():
        return ORTAMLAR[ortam_idx]

    def onundeki_istasyon():
        # Oyuncunun baktığı yönde 1.6 birim ilerideki hücreye bak
        tx = int(px + math.cos(aci) * 1.35)
        ty = int(py + math.sin(aci) * 1.35)
        if 0 <= ty < len(HARITA) and 0 <= tx < len(HARITA[0]):
            ch = HARITA[ty][tx]
            if ch in ISTASYON_TIPLERI:
                return ch, ISTASYON_TIPLERI[ch]
        return None, None

    def degerlendir(ort):
        nonlocal puan, mesaj
        isl = aktif_islem()
        if ort["ad"] in isl["ideal"]:
            kazanc = 50
            if isl["ad"] == GOREVLER[gorev_idx]["hedef_islem"] and ort["ad"] in GOREVLER[gorev_idx]["hedef_ortam"]:
                kazanc += GOREVLER[gorev_idx]["puan"]
                gorev_idx_yeni = (gorev_idx + 1) % len(GOREVLER)
                globals()["_g_idx"] = gorev_idx_yeni
            puan += kazanc
            mesaj = f"DOĞRU SEÇİM (+{kazanc} puan)! {isl['neden']}"
        elif ort["ad"] in isl["riskli"]:
            puan += 15
            mesaj = f"RİSKLİ SEÇİM (+15 puan). {ort['not']}"
        else:
            puan = max(0, puan - 30)
            mesaj = f"HATALI SEÇİM (-30 puan)! {isl['yanlis']}"

    def etkilesim():
        nonlocal kutuk_durum, bekleme_sayac, soguma_gecen, ortam_idx, mesaj
        ch, info = onundeki_istasyon()
        isl = aktif_islem()
        if not info:
            mesaj = "Önünde bir istasyon yok. Tezgâh, Fırın, Bekletme veya Soğutma noktasına yaklaş."
            return

        tip, baslik, _, s_idx = info
        if tip == "danisma":
            mesaj = f"Danışma: {isl['ad']} -> İdeal: {', '.join(isl['ideal'])}. {isl['neden']}"
        elif tip == "tezgah" and kutuk_durum in ("tezgah", "tamamlandi"):
            kutuk_durum = "elde"
            kutuk_T = 25.0
            bekleme_sayac = 0.0
            soguma_gecen = 0.0
            mesaj = "Ham kütük alındı! Fırına (2) gidip [E] ile ısıtmaya başla."
        elif tip == "firin" and kutuk_durum == "elde":
            kutuk_durum = "isiniyor"
            mesaj = f"Fırında ısıtılıyor ({isl['hedef_T']} °C). Sonra Bekletme Tezgâhına (3) al."
        elif tip == "bekleme" and kutuk_durum in ("isiniyor", "elde"):
            kutuk_durum = "beklemede"
            bekleme_sayac = 0.0
            mesaj = "Bekletme başladı: Sıcaklık parçanın her yerine homojen dağılıyor..."
        elif tip == "bekleme" and kutuk_durum == "onay_bekliyor":
            kutuk_durum = "elde"
            mesaj = "Sıcaklık dağılımı onaylandı! Kütük elinde; Soğutma istasyonuna götür ve [E] bas."
        elif tip == "sogutma" and kutuk_durum == "elde" and s_idx is not None:
            ortam_idx = s_idx
            ort = aktif_ortam()
            kutuk_durum = "soguyor"
            soguma_gecen = 0.0
            mesaj = f"{ort['ad']} soğutma istasyonunda soğutuluyor..."

    calisiyor = True
    while calisiyor:
        dt = min(saat.tick(60) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                calisiyor = False
            elif event.type == pygame.MOUSEMOTION and pygame.event.get_grab():
                dx, _ = event.rel
                aci += dx * 0.0028
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    grab = not pygame.event.get_grab()
                    pygame.event.set_grab(grab)
                    pygame.mouse.set_visible(not grab)
                elif event.key == pygame.K_e:
                    etkilesim()
                elif event.key == pygame.K_c and kutuk_durum in ("beklemede", "onay_bekliyor"):
                    kutuk_durum = "elde"
                    mesaj = "Soğutmaya geçiş onaylandı! Kütük elinde; soğutma istasyonuna gidip [E] bas."
                elif event.key == pygame.K_SPACE:
                    simulasyon_aktif = not simulasyon_aktif
                elif event.key == pygame.K_r:
                    kutuk_durum = "tezgah"
                    kutuk_T = 25.0
                    bekleme_sayac = 0.0
                    soguma_gecen = 0.0
                    mesaj = "Çevrim sıfırlandı. Tezgâha (1) gidip [E] ile kütük al."
                elif event.key == pygame.K_1:
                    celik_idx = (celik_idx + 1) % len(CELIKLER)
                elif event.key == pygame.K_2:
                    islem_idx = (islem_idx + 1) % len(ISLEMLER)
                elif event.key == pygame.K_3:
                    ortam_idx = (ortam_idx + 1) % len(ORTAMLAR)
                elif event.key == pygame.K_LEFTBRACKET:
                    soguma_carpan = max(0.5, round(soguma_carpan - 0.2, 1))
                elif event.key == pygame.K_RIGHTBRACKET:
                    soguma_carpan = min(2.5, round(soguma_carpan + 0.2, 1))

        tuslar = pygame.key.get_pressed()
        if tuslar[pygame.K_LEFT]:
            aci -= 2.2 * dt
        if tuslar[pygame.K_RIGHT]:
            aci += 2.2 * dt

        ileri = 0.0
        yan = 0.0
        if tuslar[pygame.K_w] or tuslar[pygame.K_UP]:
            ileri += 1.0
        if tuslar[pygame.K_s] or tuslar[pygame.K_DOWN]:
            ileri -= 1.0
        if tuslar[pygame.K_d]:
            yan += 1.0
        if tuslar[pygame.K_a]:
            yan -= 1.0

        if ileri != 0.0 or yan != 0.0:
            hiz = 3.2 * dt
            vx = (math.cos(aci) * ileri - math.sin(aci) * yan) * hiz
            vy = (math.sin(aci) * ileri + math.cos(aci) * yan) * hiz
            nx, ny = px + vx, py + vy
            if not duvar_mi(int(nx + 0.22 * np.sign(vx)), int(py)) and not duvar_mi(int(nx - 0.22 * np.sign(vx)), int(py)):
                px = nx
            if not duvar_mi(int(px), int(ny + 0.22 * np.sign(vy))) and not duvar_mi(int(px), int(ny - 0.22 * np.sign(vy))):
                py = ny

        # Simülasyon adımları
        isl = aktif_islem()
        ort = aktif_ortam()
        if simulasyon_aktif:
            if kutuk_durum == "isiniyor":
                kutuk_T = min(float(isl["hedef_T"]), kutuk_T + 200.0 * dt)
                if kutuk_T >= isl["hedef_T"] - 0.5:
                    mesaj = "Hedef sıcaklığa ulaşıldı! Bekletme Tezgâhına (3) gidip [E] ile bekletmeye al."
            elif kutuk_durum == "beklemede":
                bekleme_sayac += dt
                if bekleme_sayac >= isl["bekleme_sure"]:
                    kutuk_durum = "onay_bekliyor"
                    mesaj = "Sıcaklık her yere dağıldı! Soğutmaya geçmek için [C] bas."
            elif kutuk_durum == "soguyor":
                soguma_gecen += dt
                etkin_hiz = (ort["hiz"] / soguma_carpan) * 2.2
                kutuk_T = max(25.0, kutuk_T - (kutuk_T - 25.0) * etkin_hiz * dt - 12.0 * dt)
                if kutuk_T <= 26.0:
                    kutuk_T = 25.0
                    son_soguma_sure = round(soguma_gecen, 1)
                    son_ortam_adi = ort["ad"]
                    kutuk_durum = "tamamlandi"
                    degerlendir(ort)

        # FPS Raycasting çizimi
        fps_surf.fill((15, 23, 42))
        pygame.draw.rect(fps_surf, (24, 34, 52), (0, fps_h // 2, fps_w, fps_h // 2))

        sutun_w = fps_w / isik_sayisi
        for i in range(isik_sayisi):
            oran = (i / isik_sayisi) - 0.5
            isik_aci = aci + oran * fov
            dx = math.cos(isik_aci)
            dy = math.sin(isik_aci)

            mesafe = 0.0
            carpan_ch = "#"
            while mesafe < 14.0:
                mesafe += 0.05
                rx = px + dx * mesafe
                ry = py + dy * mesafe
                gx, gy = int(rx), int(ry)
                if gy < 0 or gy >= len(HARITA) or gx < 0 or gx >= len(HARITA[0]):
                    carpan_ch = "#"
                    break
                ch = HARITA[gy][gx]
                if ch != ".":
                    carpan_ch = ch
                    break

            # Balık gözü düzeltmesi
            duz_mesafe = max(0.15, mesafe * math.cos(isik_aci - aci))
            duvar_yuk = min(fps_h, int(fps_h / duz_mesafe))
            ust = (fps_h - duvar_yuk) // 2

            if carpan_ch in ISTASYON_TIPLERI:
                baz_renk = ISTASYON_TIPLERI[carpan_ch][2]
            else:
                baz_renk = (71, 85, 105)

            golge = float(np.clip(1.0 / (1.0 + duz_mesafe * 0.14), 0.25, 1.0))
            renk = (int(baz_renk[0] * golge), int(baz_renk[1] * golge), int(baz_renk[2] * golge))
            pygame.draw.rect(fps_surf, renk, (int(i * sutun_w), ust, int(sutun_w) + 1, duvar_yuk))

        # Ortada FPS nişangâhı (+)
        cx, cy = fps_w // 2, fps_h // 2
        pygame.draw.line(fps_surf, (250, 204, 21), (cx - 10, cy), (cx + 10, cy), 2)
        pygame.draw.line(fps_surf, (250, 204, 21), (cx, cy - 10), (cx, cy + 10), 2)

        # Elde taşınan veya aktif ham kütük FPS görünümü
        if kutuk_durum != "tezgah":
            k_renk = sicaklik_rengi(kutuk_T)
            k_pts = [
                (cx - 58, fps_h - 45), (cx - 32, fps_h - 115), (cx + 18, fps_h - 125),
                (cx + 68, fps_h - 95), (cx + 55, fps_h - 38), (cx - 5, fps_h - 28),
            ]
            pygame.draw.polygon(fps_surf, k_renk, k_pts)
            pygame.draw.polygon(fps_surf, (248, 250, 252), k_pts, 2)
            fps_surf.blit(font_normal.render(f"KÜTÜK: {kutuk_T:.0f} °C ({kutuk_durum})", True, (254, 240, 138)), (cx - 95, fps_h - 150))

        # Önündeki istasyon ipucu
        _, on_info = onundeki_istasyon()
        if on_info:
            pygame.draw.rect(fps_surf, (15, 23, 42), (cx - 170, 14, 340, 30), border_radius=6)
            fps_surf.blit(font_normal.render(f"Önünde: {on_info[1]}  —  [E] Etkileşim", True, (125, 211, 252)), (cx - 155, 20))

        ekran.fill((15, 23, 42))
        ekran.blit(fps_surf, fps_rect.topleft)
        pygame.draw.rect(ekran, (56, 189, 248), fps_rect, 2)

        # Üst HUD şeridi
        pygame.draw.rect(ekran, (30, 41, 59), (20, 16, 1320, 82), border_radius=8)
        ekran.blit(
            font_baslik.render(
                f"FPS ISIL İŞLEM HATTI | Çelik: {CELIKLER[celik_idx][0]} [1] | İşlem: {isl['ad']} ({isl['hedef_T']}°C) [2] | Ortam: {ort['ad']} [3] | Süre: {soguma_carpan:.1f}x [[/]] | Puan: {puan}",
                True, (248, 250, 252),
            ),
            (34, 24),
        )
        ekran.blit(font_normal.render(f"Durum: {mesaj}", True, (254, 240, 138)), (34, 54))

        # Alt bilgi şeridi
        pygame.draw.rect(ekran, (30, 41, 59), (20, 682, 940, 118), border_radius=8)
        ekran.blit(font_normal.render(f"Bekletme Nedeni: Sıcaklık her yere (iç-dış) homojen dağılsın. | Çelik: {CELIKLER[celik_idx][1]}", True, (187, 247, 208)), (34, 692))
        ekran.blit(font_kucuk.render(f"Neden İdeal ({', '.join(isl['ideal'])}): {isl['neden']}", True, (226, 232, 240)), (34, 720))
        ekran.blit(font_kucuk.render(f"Yanlış Seçilirse: {isl['yanlis']}", True, (252, 165, 165)), (34, 744))
        ekran.blit(font_kucuk.render("[WASD] Yürü | [Fare/Oklar] Bak | [E] Al/Bırak | [C] Soğutmaya Geç | [SPACE] Durdur | [R] Sıfırla | [ESC] Fare Kilidi", True, (125, 211, 252)), (34, 770))

        # Sağ Mühendislik Danışma, Soğuma Süresi Farkları ve Görev Paneli
        pygame.draw.rect(ekran, (30, 41, 59), (976, 110, 364, 690), border_radius=8)
        pygame.draw.rect(ekran, (56, 189, 248), (976, 110, 364, 690), 2, border_radius=8)

        ry = 124
        ekran.blit(font_baslik.render("MÜHENDİSLİK DANIŞMA & SÜRE RAPORU", True, (56, 189, 248)), (992, ry))
        ry += 28
        ekran.blit(font_normal.render(f"İşlem: {isl['ad']}", True, (251, 146, 60)), (992, ry))
        ry += 22
        ekran.blit(font_kucuk.render(f"İdeal Ortam: {', '.join(isl['ideal'])}", True, (74, 222, 128)), (992, ry))
        ry += 22

        tuz_s = round(ORTAMLAR[0]["temel_sure"] * soguma_carpan, 1)
        sec_s = round(ort["temel_sure"] * soguma_carpan, 1)
        ekran.blit(font_kucuk.render(f"Seçili ({ort['ad']}): ~{sec_s} sn (Tuzlu Su fark: +{round(sec_s - tuz_s, 1)} sn)", True, (254, 240, 138)), (992, ry))
        ry += 24

        for o in ORTAMLAR:
            sv = round(o["temel_sure"] * soguma_carpan, 1)
            df = round(sv - tuz_s, 1)
            ekran.blit(font_kucuk.render(f"• {o['ad']:10s}: ~{sv:4.1f} sn (+{df:4.1f} sn)", True, o["renk"]), (992, ry))
            ry += 20

        if son_soguma_sure is not None and son_ortam_adi is not None:
            ry += 6
            ekran.blit(font_kucuk.render(f"Son Soğuma ({son_ortam_adi}): {son_soguma_sure:.1f} sn", True, (74, 222, 128)), (992, ry))
            ry += 22

        g = GOREVLER[gorev_idx]
        ry += 10
        pygame.draw.line(ekran, (71, 85, 105), (992, ry), (1324, ry), 1)
        ry += 12
        ekran.blit(font_baslik.render(f"GÖREV MODU (Puan: {puan})", True, (250, 204, 21)), (992, ry))
        ry += 24
        ekran.blit(font_normal.render(g["baslik"], True, (248, 250, 252)), (992, ry))
        ry += 22
        ekran.blit(font_kucuk.render(f"İşlem: {g['hedef_islem']}", True, (187, 247, 208)), (992, ry))
        ry += 18
        ekran.blit(font_kucuk.render(f"Uygun Ortam: {', '.join(g['hedef_ortam'])}", True, (187, 247, 208)), (992, ry))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()