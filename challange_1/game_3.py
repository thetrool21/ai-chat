# susun_kata.py
import random
DAFTAR = ["udin", "cici", "sepi", "agung", "cecep", "yeni"]

def acak_huruf(kata):
    words = list(kata)
    random.shuffle(words)
    return "".join(words)

def main():
    kata = random.choice(DAFTAR)
    scramble = acak_huruf(kata)
    while scramble == kata:
        scramble = acak_huruf(kata)

    print("== susun kata ==")
    print("huruf acak:", " ".join(scramble))
    tebakan = input("susun menjadi kata: ").strip().lower()

    if tebakan == kata:
        print("✅ BETUL!!! kata:", kata)
    else:
        print("❌ salah. jawaban benar:", kata)

if __name__ == "__main__":
    main()