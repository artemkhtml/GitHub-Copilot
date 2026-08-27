import random
import tkinter as tk
from tkinter import ttk

CHOICES = ("камень", "ножницы", "бумага")

def winner(player: str, computer: str) -> str:
	if player == computer:
		return "ничья"
	if (player, computer) in {
		("камень", "ножницы"),
		("ножницы", "бумага"),
		("бумага", "камень"),
	}:
		return "игрок"
	return "компьютер"

def main() -> None:
	player_score = 0
	computer_score = 0
	draw_score = 0

	window = tk.Tk()
	window.title("Камень, ножницы, бумага")
	window.geometry("420x350")
	window.resizable(False, False)

	result_label = tk.Label(window, text="Сделайте выбор", font=("Arial", 16))
	result_label.pack(pady=25)

	score_frame = ttk.LabelFrame(window, text="Табло", padding=8)
	score_frame.pack(fill=tk.X, padx=35, pady=10)

	player_score_label = ttk.Label(score_frame, text="Победы игрока: 0")
	player_score_label.grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
	computer_score_label = ttk.Label(score_frame, text="Победы компьютера: 0")
	computer_score_label.grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
	draw_score_label = ttk.Label(score_frame, text="Ничьи: 0")
	draw_score_label.grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)

	def play(player: str) -> None:
		nonlocal player_score, computer_score, draw_score
		computer = random.choice(CHOICES)
		result = winner(player, computer)

		if result == "игрок":
			player_score += 1
			message = "Вы победили! Отличная игра!"
			result_color = "#16803c"
		elif result == "компьютер":
			computer_score += 1
			message = "Вы проиграли. Не расстраивайтесь, попробуйте ещё!"
			result_color = "#c62828"
		else:
			draw_score += 1
			message = "Ничья! Силы равны!"
			result_color = "#8a6116"

		result_label.config(
			text=f"Вы: {player}\nКомпьютер: {computer}\n{message}",
			fg=result_color,
		)
		player_score_label.config(text=f"Победы игрока: {player_score}")
		computer_score_label.config(text=f"Победы компьютера: {computer_score}")
		draw_score_label.config(text=f"Ничьи: {draw_score}")

	buttons_frame = tk.Frame(window)
	buttons_frame.pack(pady=20)
	for choice in CHOICES:
		button = tk.Button(
			buttons_frame,
			text=choice.capitalize(),
			width=12,
			command=lambda selected=choice: play(selected),
		)
		button.pack(side=tk.LEFT, padx=5)

	ttk.Button(window, text="Выйти", command=window.destroy).pack(pady=5)
	window.mainloop()

if __name__ == "__main__":
	main()
