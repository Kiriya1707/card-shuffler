import random
def main():
    cards = ["Ace", "King", "Queen", "Jack", "Joker"]
    original(cards)
    shuffle(cards)

def original(y):
    print("Original cards: ")
    for i in y:
        print(i)

def shuffle(x):
    random.shuffle(x)
    print("Shuffled cards:")
    for i in x:
        print(i)
main()