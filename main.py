import tkinter as tk
from tkinter import messagebox

from game_logic import (
    create_cards,
    check_match,
    is_game_over,
    count_pairs
)


# A játék állapotát tároló változók
cards = []
buttons = []
selected_cards = []
attempts = 0
locked = False
timer_id = None


# Eredményjelző frissítése
def update_score():
    score_label.config(
        text=f"Próbálkozások: {attempts} | "
             f"Párok: {count_pairs(cards)}/8"
    )


# A nem egyező kártyák visszafordítása
def hide_cards():
    global locked, timer_id

    for index in selected_cards:
        cards[index].hide()

        buttons[index].config(
            text="?",
            bg="#35639a",
            fg="white"
        )

    selected_cards.clear()
    locked = False
    timer_id = None


# Kártyára kattintás eseménykezelője
def on_card_click(index):
    global attempts, locked, timer_id

    card = cards[index]

    # Érvénytelen kattintások figyelmen kívül hagyása
    if locked or card.flipped or card.matched:
        return

    # Kártya felfordítása
    card.flip()

    buttons[index].config(
        text=card.value,
        bg="#dce8f8",
        fg="black"
    )

    selected_cards.append(index)

    # Két felfordított kártya ellenőrzése
    if len(selected_cards) == 2:
        attempts += 1

        first = selected_cards[0]
        second = selected_cards[1]

        if check_match(cards[first], cards[second]):

            # Egyező kártyák megjelölése
            for i in selected_cards:
                cards[i].match()

                buttons[i].config(
                    bg="#81c784",
                    fg="black"
                )

            selected_cards.clear()
            update_score()

            # Játék végének ellenőrzése
            if is_game_over(cards):
                messagebox.showinfo(
                    "Gratulálok!",
                    f"Megtaláltad az összes párt!\n"
                    f"Próbálkozások száma: {attempts}"
                )

        else:
            # Újabb kattintások ideiglenes tiltása
            locked = True

            # Visszafordítás 1 másodperc múlva
            timer_id = root.after(1000, hide_cards)

        update_score()


# Új játék indítása
def new_game():
    global cards, attempts, locked, timer_id

    # Korábbi időzített esemény törlése
    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None

    cards = create_cards()
    attempts = 0
    locked = False

    selected_cards.clear()

    # Kártyagombok alaphelyzetbe állítása
    for button in buttons:
        button.config(
            text="?",
            bg="#35639a",
            fg="white"
        )

    update_score()


# Grafikus ablak létrehozása
root = tk.Tk()
root.title("Memóriajáték")
root.resizable(False, False)
root.configure(bg="#f0f0f0")


# Címsor
title_label = tk.Label(
    root,
    text="Memóriajáték",
    font=("Arial", 24, "bold"),
    bg="#f0f0f0"
)

title_label.pack(pady=10)


# Eredményjelző
score_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#f0f0f0"
)

score_label.pack(pady=5)


# Játéktábla tárolóeleme
board = tk.Frame(root, bg="#f0f0f0")
board.pack(padx=15, pady=10)


# A 16 kártyagomb létrehozása
for i in range(16):

    button = tk.Button(
        board,
        text="?",
        width=5,
        height=2,
        font=("Arial", 24, "bold"),
        bg="#35639a",
        fg="white",
        command=lambda index=i: on_card_click(index)
    )

    button.grid(
        row=i // 4,
        column=i % 4,
        padx=4,
        pady=4
    )

    buttons.append(button)


# Új játék gomb
restart_button = tk.Button(
    root,
    text="Új játék",
    font=("Arial", 12),
    width=20,
    command=new_game
)

restart_button.pack(pady=5)


# Kilépés gomb
exit_button = tk.Button(
    root,
    text="Kilépés",
    font=("Arial", 12),
    width=20,
    command=root.destroy
)

exit_button.pack(pady=(5, 15))


# Első játék indítása
new_game()

# Grafikus eseménykezelő ciklus indítása
root.mainloop()