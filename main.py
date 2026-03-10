import random

class Dice:
    def __init__(self):
        self.last_roll = 0
        self.lucky_number = 0

    def roll(self):
        self.last_roll = random.randint(1, 6)

class Player:
    def __init__(self, number,name):
        self.isLucky = False
        self.name = name
        self.winPoint = 0
        self.dice = Dice()
        self.dice.lucky_number = number
        print("yeni oyuncu -> " + self.name)
        print("şanslı sayısı -> " + str(self.dice.lucky_number))

    def luckyCheck(self):
        if self.dice.last_roll == self.dice.lucky_number:
            print("şanslı sayı geldi")
            print("tekrardan zar atılıyor")
            return True
        return False

    def punishmentCheck(self):
        if self.winPoint >= 10:
            onlar = (self.winPoint // 10) % 10
            birler = self.winPoint % 10
            if onlar == birler:
                print("onlar basamağı ile birler basamağı aynı!")
                print("5 birim geri gidiliyor")
                self.winPoint -= 5
                if self.winPoint < 0:
                    self.winPoint = 0
                print("yeni konum -> " + str(self.winPoint))

    def basePlay(self):
        self.dice.roll()
        self.winPoint = self.dice.last_roll + self.winPoint
        print("atılan zar -> " + str(self.dice.last_roll))
        print("yeni konum -> " + str(self.winPoint))
        if(luckySquare == self.winPoint and self.isLucky == False):
            self.isLucky = True
            print("Şanslı kareye geldin artık her tur +1 zar atacaksın tebrikler")

    def victoryCheck(self):
        if self.winPoint >= 100:
            return True
        return False

    def fullPlay(self):
        # ilk oyun
        self.basePlay()
        if self.victoryCheck():
            return True
        self.punishmentCheck()

        # şanslı zar
        if self.luckyCheck():
            self.basePlay()
            if self.victoryCheck():
                return True
            self.punishmentCheck()
        return False

    def play(self):
        if self.isLucky:
            print("şanslı oyuncusun çift zar atılacak")
            self.fullPlay()
        self.fullPlay()

def randomPlayer(name):
    return Player(random.randint(1, 6), name)




# run()

print("şanslı kareyi giriniz -> ")
luckySquare = int(input())

players = [
    randomPlayer("okan"),
    randomPlayer("serhan"),
    randomPlayer("ensar"),
    randomPlayer("bilal")
]

game_over = False
while not game_over:
    for player in players:
        print("-" * 15)
        print(player.name + " sırası. Oynamak için ENTER'a bas.")
        input()
        if player.play():
            print(player.name + " oyunu kazandı! Tebrikler!")
            print("-" * 15)
            print("son sıralama:")
            print(players[0].name + " " + str(players[0].winPoint) + " puan")
            print(players[1].name + " " + str(players[1].winPoint) + " puan")
            print(players[2].name + " " + str(players[2].winPoint) + " puan")
            print(players[3].name + " " + str(players[3].winPoint) + " puan")
            game_over = True
            break

print("program kapanıyor")


#TODO: her yeni gelen zar hakkı için tekrar enter bastır ve sunumu güzelleştir