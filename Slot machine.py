import random

# Slot sembolleri
symbols = ["🍒", "🍋", "🔔", "⭐", "💎"]

# Oyuncu bakiyesi
balance = 100

def spin_slot_machine():
    return [random.choice(symbols) for _ in range(3)]

def calculate_payout(result, bet):
    if result[0] == result[1] == result[2]:
        print("Jackpot! 🎉")
        return bet * 10
    elif result[0] == result[1] or result[1] == result[2] or result[0] == result[2]:
        print("Tebrikler, iki eşleşme! 🎉")
        return bet * 2
    else:
        print("Kaybettiniz. 😢")
        return 0

while balance > 0:
    print(f"\nMevcut bakiyeniz: {balance} TL")
    try:
        bet = int(input("Bahis miktarını girin (çıkmak için 0): "))
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")
        continue

    if bet == 0:
        print("Oyundan çıkılıyor.")
        break

    if bet > balance:
        print("Yetersiz bakiye.")
        continue

    balance -= bet
    result = spin_slot_machine()
    print("Slot sonucu:", " | ".join(result))
    winnings = calculate_payout(result, bet)
    balance += winnings

print(f"\nOyun bitti. Kalan bakiyeniz: {balance} TL")
