import tkinter as tk


class Calculator:
	def __init__(self, root):
		self.root = root
		self.root.title("Калькулятор")
		self.root.resizable(False, False)

		self.expression = tk.StringVar()
		display = tk.Entry(
			root,
			textvariable=self.expression,
			font=("Arial", 24),
			justify="right",
			state="readonly",
			readonlybackground="white",
			width=14,
		)
		display.grid(row=0, column=0, columnspan=4, padx=8, pady=8, ipady=8)

		buttons = [
			("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("÷", 1, 3),
			("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("×", 2, 3),
			("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
			("0", 4, 0), ("C", 4, 1), ("⌫", 4, 2), ("+", 4, 3),
			("=", 5, 0),
		]

		for label, row, column in buttons:
			button = tk.Button(
				root,
				text=label,
				font=("Arial", 18),
				width=4,
				height=2,
				command=lambda value=label: self.press(value),
			)
			button.grid(
				row=row,
				column=column,
				columnspan=4 if label == "=" else 1,
				padx=3,
				pady=3,
			)

	def press(self, value):
		if value == "C":
			self.expression.set("")
		elif value == "⌫":
			current = self.expression.get()
			self.expression.set("" if current == "Ошибка" else current[:-1])
		elif value == "=":
			try:
				result = eval(
					self.expression.get().replace("×", "*").replace("÷", "/"),
					{"__builtins__": {}},
				)
				self.expression.set(str(result))
			except (SyntaxError, TypeError, ZeroDivisionError):
				self.expression.set("Ошибка")
		elif self.expression.get() == "Ошибка":
			self.expression.set(value)
		else:
			self.expression.set(self.expression.get() + value)


if __name__ == "__main__":
	root = tk.Tk()
	Calculator(root)
	root.mainloop()
