from tkinter import *
window = Tk()
window.title("Age Calculator")
window.geometry("400x400")
window.config(bg="lightblue")

text_name = Label(window, text="Enter Your Name", bg="lightblue")
text_name.pack(pady=10)
entry_name = Entry(window)
entry_name.pack(pady=10)

text_year = Label(window, text="Enter Current Year", bg="lightblue")
text_year.pack(pady=10)
entry_year = Entry(window)
entry_year.pack(pady=10)

text_birth = Label(window, text="Enter Your Birth Year", bg="lightblue")
text_birth.pack(pady=10)
entry_birth = Entry(window)
entry_birth.pack(pady=10)


def calculate_age():
    name = entry_name.get()
    year = entry_year.get()
    birth = entry_birth.get()
    year = int(year)
    birth = int(birth)

    calculated_age = year - birth
    text_result.config(
        text=f"Hello {name}, you are {calculated_age} years old.")
    
button = Button(window, text="Calculate Age", bg="blue",fg="white", command=calculate_age)
button.pack(pady=20)
text_result = Label(window, text="", bg="lightblue")
text_result.pack(pady=10)
window.mainloop()