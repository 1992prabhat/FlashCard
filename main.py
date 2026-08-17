import random
from tkinter import *

import pandas

BACKGROUND_COLOR = "#B1DDC6"
timer = None
current_card = {}
to_learn ={}
try:
	data = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
	original_data = pandas.read_csv("./data/french_words.csv")
	to_learn = original_data.to_dict(orient="records")
else:
	to_learn = data.to_dict(orient="records")


def next_card():
	print(len(to_learn))
	global timer, current_card
	window.after_cancel(timer)
	canvas.itemconfig(card_image, image=card_front_image)
	current_card = random.choice(to_learn)
	french_word = current_card["French"]

	canvas.itemconfig(card_title, text="French", fill="black")
	canvas.itemconfig(card_word, text=french_word, fill="black")

	timer = window.after(3000, flip_card)

def flip_card():
	global current_card
	english_word = current_card["English"]
	canvas.itemconfig(card_image, image=card_back_image)
	canvas.itemconfig(card_title, text="English", fill="white")
	canvas.itemconfig(card_word, text=english_word, fill="white")

def is_known():
	global to_learn
	to_learn.remove(current_card)
	data = pandas.DataFrame(to_learn)
	data.to_csv("./data/words_to_learn.csv", index=False)
	next_card()

window = Tk()
timer = window.after(3000, flip_card)
window.title("Flash Cards")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

check_image = PhotoImage(file="./images/right.png")
cross_image = PhotoImage(file="./images/wrong.png")
card_back_image = PhotoImage(file="./images/card_back.png")
card_front_image = PhotoImage(file="./images/card_front.png")

check_button = Button(image=check_image, highlightthickness=0, bg=BACKGROUND_COLOR, command=is_known)
check_button.grid(row=1, column=1)

cross_button = Button(image=cross_image, highlightthickness=0, bg=BACKGROUND_COLOR, command=next_card)
cross_button.grid(row=1, column=0)

canvas = Canvas(window, width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_image = canvas.create_image(400, 263, image=card_front_image)
card_title = canvas.create_text(400, 150, text="Title", font=("Ariel", 40))
card_word = canvas.create_text(400, 263, text="Word", font=("Ariel", 60))


canvas.grid(row=0, column=0, columnspan=2)

next_card()

window.mainloop()