import random

#region classes
class Dice:
    def __init__(self):
        self.last_roll = 0
        self.lucky_number = 0

    def roll(self):
        self.last_roll = random.randint(1, 6)

class Player:
    def __init__(self, number, name):
        self.isLucky = False
        self.name = name
        self.winPoint = 0
        self.dice = Dice()
        self.dice.lucky_number = number
        print(f"Yeni oyuncu: {self.name}")
        print(f"Şanslı sayısı: {self.dice.lucky_number}")

    def luckyCheck(self):
        if self.dice.last_roll == self.dice.lucky_number:
            print("--- Şanslı sayı geldi! ---")
            print("Ekstra bir zar atma hakkı kazandınız.")
            return True
        return False

    def punishmentCheck(self):
        if self.winPoint >= 10:
            onlar = (self.winPoint // 10) % 10
            birler = self.winPoint % 10
            if onlar == birler:
                print("!!! Onlar basamağı ile birler basamağı aynı! !!!")
                print("5 birim geri gidiliyor.")
                self.winPoint -= 5
                if self.winPoint < 0:
                    self.winPoint = 0
                print(f"Yeni konum: {self.winPoint}")

    def basePlay(self):
        print(f"[{self.name}] Zar atmak için ENTER'a bas...")
        input()
        self.dice.roll()
        self.winPoint += self.dice.last_roll
        print(f"Atılan zar: {self.dice.last_roll}")
        print(f"Yeni konum: {self.winPoint}")

        if self.winPoint == luckySquare and not self.isLucky:
            self.isLucky = True
            print("************************************************")
            print("Şanslı kareye geldin! Artık her tur +1 zar atacaksın.")
            print("************************************************")

    def victoryCheck(self):
        return self.winPoint >= 100

    def fullPlay(self):
        # Ana atış
        self.basePlay()
        if self.victoryCheck():
            return True
        self.punishmentCheck()

        # Şanslı sayı kontrolü ve ekstra atış
        if self.luckyCheck():
            self.basePlay()
            if self.victoryCheck():
                return True
            self.punishmentCheck()
        return False

    def play(self):
        if self.isLucky:
            print(f"\n>>> {self.name} şanslı oyuncu olduğu için çift zar hakkına sahip.")
            if self.fullPlay():  # Şanslı atış
                return True
        return self.fullPlay()  # Normal atış
#endregion

#region static methods
def randomPlayer(name):
    return Player(random.randint(1, 6), name)
#endregion

#region main loop

print("--- OYUN BAŞLIYOR ---")
print("Şanslı kareyi giriniz: ")
try:
    luckySquare = int(input())
except ValueError:
    print("Geçersiz giriş! Şanslı kare 0 olarak ayarlandı.")
    luckySquare = 0

players = [
    randomPlayer("Okan"),
    randomPlayer("Serhan"),
    randomPlayer("Ensar"),
    randomPlayer("Bilal")
]

game_over = False
while not game_over:
    for player in players:
        print("\n" + "=" * 30)
        print(f"SIRA: {player.name}")
        if player.play():
            print("\n" + "*" * 30)
            print(f"TEBRİKLER! {player.name} OYUNU KAZANDI!")
            print("*" * 30)
            print("\nSON SIRALAMA:")
            for p in players:
                print(f"{p.name}: {p.winPoint} puan")
            game_over = True
            break

print("\nProgram kapanıyor...")

#endregion