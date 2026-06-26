from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

# Language names and codes
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Bengali": "bn",
    "Punjabi": "pa",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN"
}


def translate_text():
    try:
        source_lang = source_combobox.get()
        dest_lang = dest_combobox.get()

        source_code = LANGUAGES[source_lang]
        dest_code = LANGUAGES[dest_lang]

        text = source_text.get("1.0", END).strip()

        if not text:
            dest_text.delete("1.0", END)
            dest_text.insert(END, "Please enter text to translate.")
            return

        translated = GoogleTranslator(
            source=source_code,
            target=dest_code
        ).translate(text)

        dest_text.delete("1.0", END)
        dest_text.insert(END, translated)

    except Exception as e:
        dest_text.delete("1.0", END)
        dest_text.insert(END, f"Error: {e}")


# Main Window
root = Tk()
root.title("Language Translator")
root.geometry("650x550")
root.configure(bg="#ECECEC")
root.resizable(False, False)

# Title
title_label = Label(
    root,
    text="Language Translator",
    font=("Times New Roman", 24, "bold"),
    bg="#ECECEC"
)
title_label.place(x=170, y=20)

# Source Label
source_label = Label(
    root,
    text="Source Text",
    font=("Times New Roman", 16, "bold"),
    bg="#ECECEC"
)
source_label.place(x=260, y=80)

# Source Text Box
source_text = Text(
    root,
    font=("Times New Roman", 14),
    wrap=WORD
)
source_text.pack(pady=10, padx=20)
source_text.config(height=5, width=60)

# Source Language
source_combobox = ttk.Combobox(
    root,
    values=list(LANGUAGES.keys()),
    state="readonly"
)
source_combobox.place(x=50, y=230, width=150, height=30)
source_combobox.set("English")

# Translate Button
translate_button = Button(
    root,
    text="Translate",
    font=("Arial", 12, "bold"),
    bg="lightblue",
    command=translate_text
)
translate_button.place(x=265, y=228, width=120, height=35)

# Destination Language
dest_combobox = ttk.Combobox(
    root,
    values=list(LANGUAGES.keys()),
    state="readonly"
)
dest_combobox.place(x=450, y=230, width=150, height=30)
dest_combobox.set("Hindi")

# Destination Label
dest_label = Label(
    root,
    text="Translated Text",
    font=("Times New Roman", 16, "bold"),
    bg="#ECECEC"
)
dest_label.place(x=240, y=290)

# Destination Text Box
dest_text = Text(
    root,
    font=("Times New Roman", 14),
    wrap=WORD
)
dest_text.place(x=50, y=330, width=550, height=130)

root.mainloop()