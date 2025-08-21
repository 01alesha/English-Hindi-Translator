import speech_recognition as sr
from transformers import MarianMTModel, MarianTokenizer
from datetime import datetime
import tkinter as tk
from tkinter import messagebox


model_name = "Helsinki-NLP/opus-mt-en-hi"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

def translate_to_hindi(english_text):
    inputs = tokenizer(english_text, return_tensors="pt", padding=True)
    translated = model.generate(**inputs)
    hindi_text = tokenizer.decode(translated[0], skip_special_tokens=True)
    return hindi_text

def listen_and_translate():
    now = datetime.now()
    start_time = now.replace(hour=21, minute=30, second=0, microsecond=0)  # 9:30 PM
    end_time = now.replace(hour=22, minute=0, second=0, microsecond=0)     # 10:00 PM

    if not (start_time <= now <= end_time):
        messagebox.showinfo("Rest Time", "Taking rest, see you tomorrow!")
        return

    r = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="Listening...", fg="blue")
        root.update()
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        english_text = r.recognize_google(audio, language="en-IN")
        english_label.config(text="English: " + english_text)
        
        hindi_text = translate_to_hindi(english_text)
        hindi_label.config(text="Hindi: " + hindi_text)
        
        status_label.config(text="Translation complete!", fg="green")
    except sr.UnknownValueError:
        status_label.config(text="Could not understand audio, please repeat.", fg="red")
    except sr.RequestError:
        status_label.config(text="Could not connect to speech service.", fg="red")


root = tk.Tk()
root.title("English to Hindi Voice Translator")
root.geometry("500x300")

status_label = tk.Label(root, text="Click 'Translate' to start", font=("Arial", 12))
status_label.pack(pady=10)

translate_button = tk.Button(root, text="Translate", font=("Arial", 14), command=listen_and_translate)
translate_button.pack(pady=10)

english_label = tk.Label(root, text="English: ", font=("Arial", 12), wraplength=450, justify="left")
english_label.pack(pady=5)

hindi_label = tk.Label(root, text="Hindi: ", font=("Arial", 12), wraplength=450, justify="left")
hindi_label.pack(pady=5)

root.mainloop()
