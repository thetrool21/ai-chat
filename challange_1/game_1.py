import random

print("== kuiz matematika ==")
skor = 0

for i in range(9):
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    jawaban = int(input(f"{a} + {b} = "))
    if jawaban == a + b:
        print("benar! ✅")
        skor += 1
    else:
        print(f"salah ❌, jawabannya {a+b}")

print(f"skor akhir: {skor}/9")