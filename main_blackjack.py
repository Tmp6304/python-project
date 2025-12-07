from random import randint

class Blackjack:
    def __init__(self):
        self.dealer_score = randint(1,10)
        self.player_score = 0
        self.dealer_hidden = randint(1,11)
        self.draw = ""
        self.stand = False
        self.win = False

    def game_loop(self):
        while self.win == False:
            self.draw_cards()
            self.draw_dealer()
    def draw_cards(self):
        if self.stand == False:
            self.draw = input('Hit (type hit) or stand (type stand)? enter anything to quit\n')
            if self.draw.lower() == 'hit':
                self.draw_player()
                print(f"Dealer shown card = {self.dealer_score}")
                print(f"Your current hand is value : {self.player_score}")
            elif self.draw.lower() == "stand":
                self.stand = True
                print("not drawing")
            else:
                self.win = True
                return False

    def draw_dealer(self):
        while self.stand :
            if self.dealer_score + self.dealer_hidden < 17:
                self.dealer_score += randint(1,11)
                print(f"Dealer is at : {self.dealer_score + self.dealer_hidden}")
                break
            else:
                if self.dealer_score + self.dealer_hidden < self.player_score:
                    print('YOU WIN Try again?')
                elif self.dealer_score + self.dealer_hidden > self.player_score:
                    print("boo hoo, you lost, get over it")
                else:
                    print("oh man, tie, try again?")
                self.win = True
                break
                

    def draw_player(self):
        self.player_score += randint(1,11)


game = Blackjack()
game.game_loop()