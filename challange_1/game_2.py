import pygame
import random
# insialisasi pygame
pygame.init()

# ukuran layar
lebar, tinggi = 600, 400
layar = pygame.display.set_mode((lebar, tinggi))
pygame.display.set_caption("game bola mantul")

# warna
PUTIH = (255, 255, 255)
BIRU = (0, 0, 255)

# bola
x = random.randint(50, lebar - 50)
y = random.randint(50, tinggi - 50)
radius = 20
kecepatan_x = 3
kecepatan_y = 3
# loop game
jalan = True
clock = pygame.time.Clock()

while jalan:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = false
    # gerakkan bola
    x += kecepatan_x
    y += kecepatan_y

    # pantulan
    if x - radius  <= 0 or x + radius >= lebar:
        kecepatan_x *= -1
    if y - radius  <= 0 or y + radius >= tinggi:
        kecepatan_y *= -1
    
    # gambar ulang layar
    layar.fill(PUTIH)
    pygame.draw.circle(layar, BIRU, (x, y), radius)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()