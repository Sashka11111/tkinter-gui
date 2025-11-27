from math import sqrt
from tkinter import *
from tkinter.filedialog import *
from tkinter.messagebox import *

def save_file():
    '''
    функція для збереження даних у текстовий файл
    '''
    selected_file = asksaveasfilename()  # виклик діалогового вікна для збереження у файл
    if not selected_file:
         showerror("Помилка", "Ви не вибрали файл")
         return

    try:
        data = result_label3.cget("text")

        if not data.strip():
            showerror("Помилка", "Немає результату для збереження!")
            return

        with open(selected_file, "w", encoding="utf-8") as f:
            f.write(data)
    except Exception as ex:
        showerror("Помилка", f"Овва! Виникла помилка: {ex}")

def open_file():
    '''
    функція для завантаження даних з текстового файла
    '''
    selected_file = askopenfilename()  # виклик діалогового вікна для відкриття файла (завантаження даних)
    if not selected_file:
        showerror("Помилка", "Ви не вибрали файл")
    try:
        with open(selected_file, "r", encoding="utf-8") as F:
            data = F.read().strip()  # читаємо як звичайний текст
            array_var.set(data)
    except Exception as ex:
        showerror("Помилка", f"Овва! Виникла помилка: " + str(ex))

def info():
    showinfo("Інформація про автора",
             "Лямцева Олександра Олександрівна.\nДата виконання: 27 листопада 2025 р.")

def calc():
    try:
        m = float(m_var.get())
        result = 1 / sqrt(m + 2)
        result_label.config(text=f"Результат: {result}")
    except Exception:
        showerror("Помилка", "Введіть коректне число!")

def calc_sport():
    try:
        b1 = 10 # перший день
        q = 1.1 # прогресія
        n = int(n_var.get())

        if n > 0:
            s = (b1 * (q ** n - 1)) / (q - 1)
            result_label2.config(text=f"Результат : спортсмен за {n} днів пробіжить {s} км.")
        else:
            showerror("Помилка","Помилка: значення повинно бути додатнім числом!")
    except Exception:
        showerror("Помилка","Помилка: введіть число!")

def process_array():
    try:
        # отримуємо масив, розділений пробілами
        user_input = array_var.get().strip()

        if not user_input:
            showerror("Помилка", "Введіть масив чисел!")
            return

        # перетворення на список чисел
        array = list(map(int, user_input.split()))
        new_array = []
        # додатні елементи
        for x in array:
            if x > 0:
                new_array.append(x)

        min_val = min(new_array)
        avg_val = sum(new_array) / len(new_array)
        reversed_non_zero = []

        for x in reversed(array):
            if x != 0:  # беремо тільки ненульові значення
                reversed_non_zero.append(x)

        result_text = (
            f"Масив: {array}\n"
            f"Найменший додатній елемент: {min_val}\n"
            f"Середнє арифметичне додатніх: {avg_val}\n"
            f"Ненульові елементи у зворотному порядку: {reversed_non_zero}"
        )

        result_label3.config(text=result_text)

    except ValueError:
        showerror("Помилка", "Вводьте лише цілі числа через пробіл!")

root = Tk()
root.title("Лабораторна робота 6")

m_var = StringVar()

label = Label(root, text="Завдання 1. Розрахунок за формулою 1 / sqrt(m + 2)")
label.grid(row=0, column=0, columnspan=3, ipadx=15, ipady=15)

label = Label(root, text="Введіть число m")
label.grid(row=1, column=0)

txt_entry = Entry(root, textvariable=m_var, width=30)
txt_entry.grid(row=1, column=1, ipadx=5, ipady=5, padx=10)

btn_res = Button(root, text="Обчислити", command=calc)
btn_res.grid(row=1, column=2, ipadx=5, ipady=5)

result_label = Label(root, text="")
result_label.grid(row=2, column=0, columnspan=3, pady=10)

n_var = StringVar()

label2 = Label(root, text="Завдання 2. Розрахунок задачі")
label2.grid(row=3, column=0, columnspan=3, ipadx=15, ipady=15)

label2 = Label(root, text="Введіть кількість днів")
label2.grid(row=4, column=0)

txt_entry2 = Entry(root, textvariable=n_var, width=30)
txt_entry2.grid(row=4, column=1, ipadx=5, ipady=5, padx=10)

btn_res2 = Button(root, text="Обчислити", command=calc_sport)
btn_res2.grid(row=4, column=2, ipadx=5, ipady=5)

result_label2 = Label(root, text="")
result_label2.grid(row=5, column=0, columnspan=3, pady=10)

array_var = StringVar()

label3 = Label(root, text="Завдання 3. Робота з масивами")
label3.grid(row=6, column=0, columnspan=3, ipadx=15, ipady=15)

label3 = Label(root, text="Введіть масив чисел \n через пробіл")
label3.grid(row=7, column=0)

txt_entry3 = Entry(root, textvariable=array_var, width=30)
txt_entry3.grid(row=7, column=1, ipadx=5, ipady=5, padx=10)

btn_res3 = Button(root, text="Обчислити", command=process_array)
btn_res3.grid(row=7, column=2, ipadx=5, ipady=5)

result_label3 = Label(root, text="")
result_label3.grid(row=8, column=0, columnspan=3, pady=10)

btn_one = Button(root, text="Завантажити дані", command=open_file)  # призанчаємо функцію open_file на натиснення кнопки
btn_one.grid(row=9, column=0, pady=10, padx=10)

btn_2 = Button(root, text="Зберегти дані", command=save_file)  # призанчаємо функцію save_file на натиснення кнопки
btn_2.grid(row=9, column=1, pady=10, padx=10)

btn_3 = Button(root, text="Про автора", command=info)
btn_3.grid(row=9, column=2, pady=10, padx=10)

root.mainloop()
