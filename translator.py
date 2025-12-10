from tkinter import *

from tkinter import ttk, messagebox

from deep_translator import GoogleTranslator

from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES

root = Tk()

root.geometry('1100x420')

root.resizable(0, 0)

root.config(bg='white smoke')

root.title("Language Translator")

# Heading

Label(root, text="LANGUAGE TRANSLATOR", font="arial 20 bold", bg='white smoke').pack(pady=5)



Label(root, text="Enter Text", font='arial 13 bold', bg='white smoke').place(x=200, y=60)

Input_text = Text(root, font='arial 10', height=11, wrap=WORD, padx=5, pady=5, width=60)

Input_text.place(x=30, y=100)

Label(root, text="Output", font='arial 13 bold', bg='white smoke').place(x=780, y=60)

Output_text = Text(root, font='arial 10', height=11, wrap=WORD, padx=5, pady=5, width=60)

Output_text.place(x=600, y=100)



languages = ["Detect Language"] + list(GOOGLE_LANGUAGES_TO_CODES.keys())

src_lang = ttk.Combobox(root, values=languages, width=25)

src_lang.place(x=20, y=60)

src_lang.set('Detect Language')

dest_lang = ttk.Combobox(root, values=languages[1:], width=25)

dest_lang.place(x=900, y=60)

dest_lang.set('English')



def Translate(event=None):

    try:

        text = Input_text.get(1.0, END).strip()

        if not text:

            messagebox.showwarning("Warning", "Please enter text to translate.")

            return

        src = src_lang.get()

        dest = dest_lang.get()

        src_code = None if src == "Detect Language" else GOOGLE_LANGUAGES_TO_CODES.get(src.lower())

        dest_code = GOOGLE_LANGUAGES_TO_CODES.get(dest.lower())

        translated = GoogleTranslator(source=src_code, target=dest_code).translate(text)

        

        Output_text.delete(1.0, END)

        Output_text.insert(END, translated)

    except Exception as e:

        Output_text.delete(1.0, END)

        Output_text.insert(END, f"Error: {e}")



def clear_text():

    Input_text.delete(1.0, END)

    Output_text.delete(1.0, END)

def copy_output():

    translated = Output_text.get(1.0, END).strip()

    root.clipboard_clear()

    root.clipboard_append(translated)

    messagebox.showinfo("Copied", "Output copied to clipboard!")

def swap_languages():

    src = src_lang.get()

    dest = dest_lang.get()

    if src == "Detect Language":

        messagebox.showwarning("Warning", "Cannot swap when source is Detect Language")

        return

    

    src_lang.set(dest)

    dest_lang.set(src)



Button(root, text='Translate', font='arial 12 bold', pady=5, command=Translate,

       bg='royal blue1', activebackground='sky blue', width=12).place(x=480, y=180)

Button(root, text='Clear', font='arial 12 bold', command=clear_text,

       bg='lightgrey', width=12).place(x=480, y=230)

Button(root, text='Copy Output', font='arial 12 bold', command=copy_output,

       bg='lightgreen', width=12).place(x=480, y=280)

Button(root, text='Swap', font='arial 12 bold', command=swap_languages,

       bg='gold', width=12).place(x=480, y=330)

root.bind("<Return>", Translate)

root.mainloop()