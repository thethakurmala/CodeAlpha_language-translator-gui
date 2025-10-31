from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    try:
        source_lang = combo_source.get().lower()
        target_lang = combo_destination.get().lower()
        text = source_text.get(1.0, END).strip()

        if not text:
            messagebox.showwarning("Warning", "Please enter text to translate!")
            return

        # Translation
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)

        destination_text.delete(1.0, END)
        destination_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong: {e}")

# GUI setup
root = Tk()
root.title("Language Translator")
root.geometry("600x800")
root.config(bg="lightblue")

# Heading Label
Label(root, text="🌍 Language Translator", font=("Times New Roman", 24, "bold"), bg="navy", fg="white").pack(pady=10, fill=X)

# Source Text
Label(root, text="Enter Text:", font=("Arial", 14, "bold"), bg="lightblue").pack(pady=5)
source_text = Text(root, font=("Arial", 14), wrap=WORD, height=7, width=55)
source_text.pack(padx=10)

# Language Options
langs = ["english", "hindi", "french", "spanish", "german", "japanese", "bengali", "tamil", "arabic"]

frame_lang = Frame(root, bg="lightblue")
frame_lang.pack(pady=10)

Label(frame_lang, text="From:", font=("Arial", 12, "bold"), bg="lightblue").grid(row=0, column=0, padx=5)
combo_source = ttk.Combobox(frame_lang, values=langs, font=("Arial", 12))
combo_source.grid(row=0, column=1, padx=5)
combo_source.set("english")

Label(frame_lang, text="To:", font=("Arial", 12, "bold"), bg="lightblue").grid(row=0, column=2, padx=5)
combo_destination = ttk.Combobox(frame_lang, values=langs, font=("Arial", 12))
combo_destination.grid(row=0, column=3, padx=5)
combo_destination.set("hindi")

# Translate Button
Button(root, text="Translate", font=("Arial", 14, "bold"), bg="green", fg="white", command=translate_text).pack(pady=15)

# Destination Text
Label(root, text="Translated Text:", font=("Arial", 14, "bold"), bg="lightblue").pack()
destination_text = Text(root, font=("Arial", 14), wrap=WORD, height=7, width=55)
destination_text.pack(padx=10)

root.mainloop()
