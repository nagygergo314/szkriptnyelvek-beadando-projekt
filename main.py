import tkinter as tk
from tkinter import messagebox
import logika

cards = []
buttons = []
selected_cards = []
attempts = 0
locked = False
timer_id = None

def update_score():
    score_label.config(
        text=f"Próbálkozások: {attempts} | "
             f"Párok: {logika.count_pairs(cards)}/8"
    )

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

def on_card_click(index):
    global attempts, locked, timer_id

    card = cards[index]

    if locked or card.flipped or card.matched:
        return

    card.flip()

    buttons[index].config(
        text=card.value,
        bg="#dce8f8",
        fg="black"
    )

    selected_cards.append(index)

    if len(selected_cards) == 2:
        attempts += 1

        first = selected_cards[0]
        second = selected_cards[1]

        if logika.check_match(cards[first], cards[second]):

            for i in selected_cards:
                cards[i].match()

                buttons[i].config(
                    bg="#81c784",
                    fg="black"
                )

            selected_cards.clear()
            update_score()

            if logika.is_game_over(cards):
                messagebox.showinfo(
                    "Gratulálok!",
                    f"Megtaláltad az összes párt!\n"
                    f"Próbálkozások száma: {attempts}"
                )

        else:
            locked = True

            timer_id = root.after(1000, hide_cards)

        update_score()


def new_game():
    global cards, attempts, locked, timer_id

    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None

    cards = logika.create_cards()
    attempts = 0
    locked = False

    selected_cards.clear()

    for button in buttons:
        button.config(
            text="?",
            bg="#35639a",
            fg="white"
        )

    update_score()


root = tk.Tk()
root.title("Memóriajáték")
root.resizable(False, False)
root.configure(bg="#f0f0f0")


title_label = tk.Label(
    root,
    text="Nagy Gergő - Memóriajáték",
    font=("Arial", 24, "bold"),
    bg="#f0f0f0"
)

title_label.pack(pady=10)


score_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#f0f0f0"
)

score_label.pack(pady=5)


board = tk.Frame(root, bg="#f0f0f0")
board.pack(padx=15, pady=10)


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


restart_button = tk.Button(
    root,
    text="Új játék",
    font=("Arial", 12),
    width=20,
    command=new_game
)

restart_button.pack(pady=5)


exit_button = tk.Button(
    root,
    text="Kilépés",
    font=("Arial", 12),
    width=20,
    command=root.destroy
)

exit_button.pack(pady=(5, 15))


new_game()

root.mainloop()