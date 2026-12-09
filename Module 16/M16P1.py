# Christopher Monarrez M16P1 (Using M4P1)

# Variables

# Imports Tkinter for GUI
import tkinter as tk

# Defining Exam Scores Entry
def exam_scores():
    # Gets Exam Scores From the User
    exam_1 = float(exam1_entry.get())
    exam_2 = float(exam2_entry.get())
    # Calculations

    # Calc. Total Score Total
    score_total = ((exam_1 * .6) + (exam_2 * .4))

    # Display 1
    result_label.config(text="{}".format(score_total))
    

# Display 2

# GUI For User
window = tk.Tk()
window.title("Exam Score Calculator")
window.geometry("300x250")

# Exam 1 Entry
tk.Label(window, text="Enter exam 1 score:").pack()
exam1_entry = tk.Entry(window)
exam1_entry.pack()

# Exam 2 Entry
tk.Label(window, text="Enter exam 2 score:").pack()
exam2_entry = tk.Entry(window)
exam2_entry.pack()

# Button 
tk.Button(window, text="Calculate Score", command=exam_scores).pack(pady=15)

# Display 3
result_label = tk.Label(window, text="")
result_label.pack()

# GUI Window
window.mainloop()

