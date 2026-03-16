import pygame
import random

pygame.init()

# Temel Ayarlar
hiz = 7
genislik = 1200
yukseklik = 600
goruntu_yuzeyi = pygame.display.set_mode((genislik, yukseklik))

# Fontlar
font = pygame.font.Font(None, 120)
mesaj_font = pygame.font.Font(None, 50)
kazanan_font = pygame.font.Font(None, 150)

# Renkler
SIYAH = (0, 0, 0)
GRI = (100, 100, 100)
KIRMIZI = (200, 0, 0)

skor1 = 0
skor2 = 0
kazanma_siniri = 5  # Kaçta bitsin?

# Görsel ve Ses Yüklemeleri
arkaplan = pygame.image.load("abuzhokey.png")
arkaplan = pygame.transform.scale(arkaplan, (genislik, yukseklik))
ball = pygame.image.load("ball.png")
ball = pygame.transform.scale(ball, (50, 50))
ball_koordinati = ball.get_rect()
ball_koordinati.center = (genislik // 2, yukseklik // 2)

carpma_sesi = pygame.mixer.Sound("acarpmases.mp3")
gol_sesi = pygame.mixer.Sound("agol.mpeg")
pygame.mixer.music.load("aoyunses.mp3")
pygame.mixer.music.play(-1)

# Başlangıç Hızları
top_hiz_x = 7
top_hiz_y = 7

oyuncu1_rect = pygame.Rect(30, yukseklik // 2 - 40, 15, 80)
oyuncu2_rect = pygame.Rect(genislik - 45, yukseklik // 2 - 40, 15, 80)

saat = pygame.time.Clock()
durum = True
oyun_hareketli = False
oyun_bitti = False  # Maçın bitip bitmediğini kontrol eder

while durum:
    for etkinlik in pygame.event.get():
        if etkinlik.type == pygame.QUIT:
            durum = False
        if etkinlik.type == pygame.KEYDOWN:
            if not oyun_hareketli and not oyun_bitti:
                oyun_hareketli = True
            if oyun_bitti:  # Oyun bittiyse bir tuşla skorları sıfırla
                skor1 = 0
                skor2 = 0
                oyun_bitti = False

    if oyun_hareketli and not oyun_bitti:
        tuslar = pygame.key.get_pressed()
        if tuslar[pygame.K_w] and oyuncu1_rect.top > 0:
            oyuncu1_rect.y -= hiz
        if tuslar[pygame.K_s] and oyuncu1_rect.bottom < yukseklik:
            oyuncu1_rect.y += hiz
        if tuslar[pygame.K_UP] and oyuncu2_rect.top > 0:
            oyuncu2_rect.y -= hiz
        if tuslar[pygame.K_DOWN] and oyuncu2_rect.bottom < yukseklik:
            oyuncu2_rect.y += hiz

        ball_koordinati.x += top_hiz_x
        ball_koordinati.y += top_hiz_y

        # Duvar Çarpması
        if ball_koordinati.top <= 0 or ball_koordinati.bottom >= yukseklik:
            top_hiz_y *= -1
            carpma_sesi.play()

        # Çubuk Çarpması + Hızlanma + Rastgele Açı
        if ball_koordinati.colliderect(oyuncu1_rect) or ball_koordinati.colliderect(oyuncu2_rect):
            top_hiz_x *= -1.1  # Her vuruşta %10 hızlanır
            top_hiz_y = random.randint(-8, 8)  # Açı tamamen değişir
            carpma_sesi.play()

        # Gol Kontrolü
        if ball_koordinati.left <= 0:
            skor2 += 1
            gol_sesi.play()
            ball_koordinati.center = (genislik // 2, yukseklik // 2)
            top_hiz_x = 7  # Hızı normale döndür
            top_hiz_y = 7
            oyun_hareketli = False

        if ball_koordinati.right >= genislik:
            skor1 += 1
            gol_sesi.play()
            ball_koordinati.center = (genislik // 2, yukseklik // 2)
            top_hiz_x = -7
            top_hiz_y = 7
            oyun_hareketli = False

        # Maç Bitti mi?
        if skor1 == kazanma_siniri or skor2 == kazanma_siniri:
            oyun_bitti = True
            oyun_hareketli = False

    # --- ÇİZİM ---
    goruntu_yuzeyi.blit(arkaplan, (0, 0))

    # Skorlar (Siyah ve net)
    skor_yazi1 = font.render(str(skor1), True, SIYAH)
    skor_yazi2 = font.render(str(skor2), True, SIYAH)
    goruntu_yuzeyi.blit(skor_yazi1, (genislik // 2 - 150, 40))
    goruntu_yuzeyi.blit(skor_yazi2, (genislik // 2 + 80, 40))

    goruntu_yuzeyi.blit(ball, ball_koordinati)
    pygame.draw.rect(goruntu_yuzeyi, (255, 255, 0), oyuncu1_rect)
    pygame.draw.rect(goruntu_yuzeyi, (255, 0, 255), oyuncu2_rect)

    # Maç Sonu Ekranı
    if oyun_bitti:
        if skor1 == kazanma_siniri:
            mesaj = kazanan_font.render("1. OYUNCU KAZANDI!", True, KIRMIZI)
        else:
            mesaj = kazanan_font.render("2. OYUNCU KAZANDI!", True, KIRMIZI)
        goruntu_yuzeyi.blit(mesaj, (genislik // 2 - 450, yukseklik // 2 - 50))

        tekrar_mesaj = mesaj_font.render("Yeniden oynamak icin bir tusa basin", True, SIYAH)
        goruntu_yuzeyi.blit(tekrar_mesaj, (genislik // 2 - 250, yukseklik // 2 + 100))

    elif not oyun_hareketli:
        bilgi = mesaj_font.render("BASLAMAK ICIN BIR TUSA BAS", True, GRI)
        goruntu_yuzeyi.blit(bilgi, (genislik // 2 - 250, yukseklik // 2 + 150))

    pygame.display.update()
    saat.tick(60)

pygame.quit()