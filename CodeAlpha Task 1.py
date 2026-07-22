import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

class TranslationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Language Translation Tool")
        self.root.geometry("550x500")
        self.root.configure(bg="#f4f6f9")

        # Title
        title_label = tk.Label(root, text="AI Language Translator", font=("Helvetica", 16, "bold"), bg="#f4f6f9", fg="#2c3e50")
        title_label.pack(pady=15)

        # Input Text Area
        tk.Label(root, text="Enter Text (Auto-detects Language):", font=("Helvetica", 10, "bold"), bg="#f4f6f9", fg="#34495e").pack(anchor="w", padx=40)
        self.input_text = tk.Text(root, height=6, width=55, font=("Helvetica", 10), bd=2, relief="groove")
        self.input_text.pack(pady=5)

        # Language Selection Framework
        lang_frame = tk.Frame(root, bg="#f4f6f9")
        lang_frame.pack(pady=10)
        
        tk.Label(lang_frame, text="Target Language: ", font=("Helvetica", 10, "bold"), bg="#f4f6f9").grid(row=0, column=0, padx=5)
        
        # Dictionary of common languages supported by deep-translator
        self.languages = {
            "English": "en", "Spanish": "es", "French": "fr", "German": "de", 
            "Urdu": "ur", "Arabic": "ar", "Chinese": "zh-CN", "Hindi": "hi"
        }
        
        self.lang_choice = ttk.Combobox(lang_frame, values=list(self.languages.keys()), state="readonly", width=15)
        self.lang_choice.set("English")
        self.lang_choice.grid(row=0, column=1, padx=5)

        # Action Buttons
        btn_frame = tk.Frame(root, bg="#f4f6f9")
        btn_frame.pack(pady=10)

        translate_btn = tk.Button(btn_frame, text="Translate", command=self.translate_text, bg="#3498db", fg="white", font=("Helvetica", 10, "bold"), padx=15, pady=5, bd=0, cursor="hand2")
        translate_btn.grid(row=0, column=0, padx=10)

        copy_btn = tk.Button(btn_frame, text="Copy Output", command=self.copy_to_clipboard, bg="#2ecc71", fg="white", font=("Helvetica", 10, "bold"), padx=15, pady=5, bd=0, cursor="hand2")
        copy_btn.grid(row=0, column=1, padx=10)

        # Output Text Area
        tk.Label(root, text="Translated Output:", font=("Helvetica", 10, "bold"), bg="#f4f6f9", fg="#34495e").pack(anchor="w", padx=40)
        self.output_text = tk.Text(root, height=6, width=55, font=("Helvetica", 10), bd=2, relief="groove", bg="#eaeded")
        self.output_text.pack(pady=5)

    def translate_text(self):
        text_to_translate = self.input_text.get("1.0", tk.END).strip()
        target_lang_name = self.lang_choice.get()
        target_lang_code = self.languages[target_lang_name]

        if not text_to_translate:
            messagebox.showwarning("Warning", "Please enter some text to translate.")
            return

        try:
            # Using deep-translator to process request via Google Translate
            translated = GoogleTranslator(source='auto', target=target_lang_code).translate(text_to_translate)
            
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, translated)
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed: {str(e)}")

    def copy_to_clipboard(self):
        translated_content = self.output_text.get("1.0", tk.END).strip()
        if translated_content:
            self.root.clipboard_clear()
            self.root.clipboard_append(translated_content)
            messagebox.showinfo("Success", "Text copied to clipboard successfully!")
        else:
            messagebox.showwarning("Warning", "Nothing to copy yet.")

if __name__ == "__main__":
    window = tk.Tk()
    app = TranslationApp(window)
    window.mainloop()
