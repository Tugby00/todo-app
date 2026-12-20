import os

if os.path.exists("gorevler.txt"):
    with open ("gorevler.txt", "r", encoding= "utf-8") as f:
        gorevler = f.read().splitlines()
else:
    gorevler = []          


while True:
    isim = input ("Yeni görev (çıkmak için q): ")
    if isim == "q":
        break
    gorevler.append(isim)

print("Görevlerin:")
for i, gorev in enumerate(gorevler, start=1):
    print(f"{i}. {gorev}")

with open("gorevler.txt", "w", encoding="utf-8") as f:
    for gorev in gorevler:
        f.write(gorev + "\n")