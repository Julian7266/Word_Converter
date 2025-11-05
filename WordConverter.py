import tkinter as tk
from tkinter import scrolledtext, messagebox
from docx import Document

class WordFileConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text to Word Document Converter")


        self.scrolled_text = scrolledtext.ScrolledText(root, width=50, height=20)
        self.scrolled_text.pack(pady=10)


        self.convert_button = tk.Button(root, text="Convert to Word", command=self.convert_to_word)
        self.convert_button.pack(pady=10)


    def convert_to_word(self):

        text_content = self.scrolled_text.get("1.0", tk.END).strip()
        if not text_content:
            messagebox.showwarning("Warning", "Please enter some text to convert.")
            return


        doc_filename = "output.docx"
        self.save_to_word(doc_filename, text_content)
        messagebox.showinfo("Success", f"Text saved as {doc_filename}")

    def save_to_word(self, filename, content):

        doc = Document()
        
        doc.add_paragraph(content)

        doc.save(filename)

if __name__=="__main__":
    root = tk.Tk()
    app = WordFileConverterApp(root)
    root.mainloop()
        
  


    
        
