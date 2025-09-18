import tkinter as tk
from tkinter import scrolledtext
from transformers import pipeline

# Load the pretrained Hugging Face NER model
ner_pipe = pipeline("ner", model="dslim/bert-base-NER", grouped_entities=True)

def run_ner():
    input_text = input_box.get("1.0", tk.END).strip()
    if not input_text:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "Please enter some text.")
        return

    results = ner_pipe(input_text)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "Named Entities:\n\n")
    for r in results:
        word = r['word'].strip()
        label = r['entity_group']
        score = r['score']
        output_box.insert(tk.END, f"{word} → {label} ({score:.2f})\n")

# GUI Setup
root = tk.Tk()
root.title("Named Entity Recognition - Hugging Face")
root.geometry("900x700")

# Input Box
tk.Label(root, text="Input Text:").pack(anchor="w", padx=10, pady=(10, 0))
input_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=12, font=("Consolas", 12))
input_box.pack(fill="both", padx=10, pady=5, expand=True)

# Button
tk.Button(root, text="Run NER", command=run_ner, font=("Arial", 12, "bold")).pack(pady=10)

# Output Box
tk.Label(root, text="Output:").pack(anchor="w", padx=10)
output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=18, font=("Consolas", 12))
output_box.pack(fill="both", padx=10, pady=(5, 10), expand=True)

root.mainloop()
