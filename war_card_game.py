#!/usr/bin/env python3
"""War — the classic card battle. Higher card wins the round.

Rules: the deck is split in two. Each round both sides play their
top card; the higher rank wins both cards. On a tie, it's WAR:
each side plays three cards face-down and one face-up, and the
higher face-up card wins the whole pile. Win all 52 cards to win.
"""
import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
VALUES = {r: i + 2 for i, r in enumerate(RANKS)}
SUITS = ["♠", "♥", "♦", "♣"]


def build_deck():
    deck = [(r, s) for s in SUITS for r in RANKS]
    random.shuffle(deck)
    return deck


def show(card):
    return f"{card[0]}{card[1]}"


def main():
    print("=== War ===")
    print("Higher card wins the round. Tie = WAR! Win all 52 cards to win.")
    print("Press Enter each round, 'q' + Enter to quit.\n")
    deck = build_deck()
    player, computer = deck[:26], deck[26:]
    random.shuffle(player)
    random.shuffle(computer)
    round_no = 0
    while player and computer and round_no < 500:
        round_no += 1
        try:
            cmd = input(f"Round {round_no} — You: {len(player)} cards, Computer: {len(computer)} cards. [Enter/q]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGame stopped.")
            break
        if cmd == "q":
            print("Thanks for playing!")
            return
        pile = []
        while True:
            if not player or not computer:
                break
            p_card, c_card = player.pop(0), computer.pop(0)
            pile += [p_card, c_card]
            print(f"  You play {show(p_card)}  vs  Computer plays {show(c_card)}")
            if VALUES[p_card[0]] > VALUES[c_card[0]]:
                random.shuffle(pile)
                player.extend(pile)
                print(f"  You win {len(pile)} cards!")
                break
            if VALUES[c_card[0]] > VALUES[p_card[0]]:
                random.shuffle(pile)
                computer.extend(pile)
                print(f"  Computer wins {len(pile)} cards.")
                break
            print("  ⚔️  WAR! Three cards down, one up...")
            if len(player) < 4:
                print("  You don't have enough cards for war — computer wins the game.")
                player = []
                break
            if len(computer) < 4:
                print("  Computer doesn't have enough cards for war — you win the game!")
                computer = []
                break
            pile += [player.pop(0) for _ in range(3)]
            pile += [computer.pop(0) for _ in range(3)]
    print(f"\n=== After {round_no} rounds ===")
    print(f"You: {len(player)} cards | Computer: {len(computer)} cards")
    if len(player) > len(computer):
        print("YOU WIN THE WAR! 🎉")
    elif len(computer) > len(player):
        print("Computer wins the war.")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    main()
