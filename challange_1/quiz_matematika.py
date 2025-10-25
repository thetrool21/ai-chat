import random


skor = 0
for i in range(5):
    x = random.randint(1, 10)
    y = random.randint(1, 10)

    print("berapa hasil dari soal ini")
    jawaban = int(input(f"{x} + {y} = "))
    if jawaban == x + y:
        print("Benar! ✅")
        skor += 1
    else:
        print(f"Salah ❌, jawabannya {x+y}")

print(f"skor akhir: {skor}/5")
