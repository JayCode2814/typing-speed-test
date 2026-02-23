import tkinter as tk
import random
import time

test_started = False
start_time = 0

window = tk.Tk()
window.title("Typing Speed Test")
window.geometry("600x400")

sentences = [
    "Python is powerful and easy to learn",
    "Practice daily to become better at coding",
    "Consistency builds real programming skill",
    "He is no James Bond; his name is Roger Moore.",
    "She used her own hair in the soup to give it more flavor."
]

sentence = random.choice(sentences)

sentence_label = tk.Label(window, text=sentence, wraplength=600, font=("Arial", 14))
sentence_label.pack(pady=20)

entry = tk.Entry(window, width=40, font=("Arial", 14))
entry.pack(pady=20)

start_time = 0

status_label = tk.Label(window, text="", font=("Arial", 15))
status_label.pack(pady=10)

def start_test():
    global start_time, test_started
    start_time = time.time()
    test_started = True
    status_label.config(text="Test has started")

start_button = tk.Button(window, text="Start", command=start_test)
start_button.pack(pady=10)


result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=20)

def finish_test():
    if not test_started:
        status_label.config(text="Click Start first!")
        return

    end_time = time.time()
    time_taken = end_time - start_time

    typed_text = entry.get()
    word_count = len(typed_text.split())

    wpm = (word_count / time_taken) * 60
    original_words = sentence.split()
    typed_words = typed_text.split()

    correct = 0
    for i in range(min(len(original_words), len(typed_words))):
        if original_words[i] == typed_words[i]:
            correct += 1

    accuracy = (correct / len(original_words)) * 100

    result_label.config(
        text=f"Time: {round(time_taken, 2)} sec | WPM: {round(wpm, 2)} | Accuracy: {round(accuracy, 2)}%"
    )

finish_button = tk.Button(window, text="Finish", command=finish_test)
finish_button.pack(pady=10)

def reset_test():
    global test_started, start_time

    test_started = False
    start_time = 0

    # New sentence
    new_sentence = random.choice(sentences)
    sentence_label.config(text=new_sentence)

    # Clear input box
    entry.delete(0, tk.END)

    # Clear labels
    status_label.config(text="")
    result_label.config(text="")

retake_button = tk.Button(window,text='Reset',command=reset_test)
retake_button.pack(pady=10)

window.mainloop()