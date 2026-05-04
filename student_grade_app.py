from tkinter import *

# create window
root = Tk()
root.title("Student Grade App")
root.geometry("550x650")
root.configure(bg="light yellow")
root.resizable(0, 0)

entries_scores = []
entries_weights = []

# title
Label(root, text="Student Grade App", font=("Arial", 16, "bold"), bg="light yellow").pack(pady=10)

# ask how many grades
Label(root, text="How many grades do you want to enter?", bg="light yellow").pack()
num_grades_entry = Entry(root)
num_grades_entry.pack(pady=5)

# frame for dynamic entry boxes
entry_frame = Frame(root, bg="light yellow")
entry_frame.pack(pady=10)

# output label
output = Label(root, text="", bg="white", width=45, height=10, justify=LEFT, anchor="nw")
output.pack(pady=15)

# create grade fields
def create_fields():
    global entries_scores, entries_weights

    for widget in entry_frame.winfo_children():
        widget.destroy()

    entries_scores = []
    entries_weights = []

    try:
        num = int(num_grades_entry.get())
        if num <= 0:
            output.config(text="Error: Enter a number greater than 0.")
            return
    except:
        output.config(text="Error: Please enter a whole number.")
        return

    for i in range(num):
        Label(entry_frame, text=f"Score {i+1}", bg="light yellow").grid(row=i, column=0, padx=5, pady=3)
        score_entry = Entry(entry_frame, width=10)
        score_entry.grid(row=i, column=1, padx=5, pady=3)

        Label(entry_frame, text=f"Weight {i+1} (%)", bg="light yellow").grid(row=i, column=2, padx=5, pady=3)
        weight_entry = Entry(entry_frame, width=10)
        weight_entry.grid(row=i, column=3, padx=5, pady=3)

        entries_scores.append(score_entry)
        entries_weights.append(weight_entry)

    output.config(text=f"{num} grade fields created.")

# get scores and weights
def get_data():
    try:
        scores = [float(entry.get()) for entry in entries_scores]
        weights = [float(entry.get()) for entry in entries_weights]
        return scores, weights
    except:
        output.config(text="Error: Please enter numbers only.")
        return None, None

# show weighted average and highest score
def show_average():
    scores, weights = get_data()
    if scores is None or weights is None:
        return

    if sum(weights) != 100:
        output.config(text="Error: Weights must add up to 100%.")
        return

    weighted_avg = sum(score * weight for score, weight in zip(scores, weights)) / 100
    high = max(scores)

    output.config(
        text=f"Scores: {scores}\n"
             f"Weights: {weights}\n"
             f"Weighted Average: {weighted_avg:.2f}\n"
             f"Highest Score: {high}"
    )

# show letter grade
def show_grade():
    scores, weights = get_data()
    if scores is None or weights is None:
        return

    if sum(weights) != 100:
        output.config(text="Error: Weights must add up to 100%.")
        return

    weighted_avg = sum(score * weight for score, weight in zip(scores, weights)) / 100

    if weighted_avg >= 90:
        grade = "A"
    elif weighted_avg >= 80:
        grade = "B"
    elif weighted_avg >= 70:
        grade = "C"
    elif weighted_avg >= 60:
        grade = "D"
    else:
        grade = "F"

    output.config(text=f"Weighted Average: {weighted_avg:.2f}\nLetter Grade: {grade}")

# clear all
def clear_all():
    num_grades_entry.delete(0, END)
    for widget in entry_frame.winfo_children():
        widget.destroy()

    entries_scores.clear()
    entries_weights.clear()
    output.config(text="")

# buttons
Button(root, text="Create Fields", command=create_fields, bg="orange").pack(pady=5)
Button(root, text="Show Average", command=show_average, bg="light blue").pack(pady=3)
Button(root, text="Show Grade", command=show_grade, bg="light green").pack(pady=3)
Button(root, text="Clear", command=clear_all, bg="salmon").pack(pady=3)

root.mainloop()