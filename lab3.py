import tkinter as tk
from PIL import Image, ImageTk, ImageFilter

ALF = ''.join([chr(x) for x in range(ord('A'), ord('Z') + 1)]) + '0123456789'
W = 800
H = 600

def set_bg_image(frame_main):
    original_image = Image.open("apps.32761.65757640785851674.d897cb82-e33d-42ad-b017-a579e32bb3e0.png")
    original_image = original_image.resize((W, H), Image.Resampling.LANCZOS)
    blurred_image = original_image.filter(ImageFilter.GaussianBlur(radius=5))
    
    bg_image = ImageTk.PhotoImage(blurred_image)
    bg_label = tk.Label(frame_main, image=bg_image)
    bg_label.image = bg_image
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)


def get_part(first_part, num, side):
    part = ''
    if side == 'left':
        for x in first_part:
            part += ALF[((ALF.index(x) - num + len(ALF)) % len(ALF))]
    else:
        for x in first_part:
            part += ALF[((ALF.index(x) + num + len(ALF)) % len(ALF))]
    return part


def is_valid(first_part):
    return len(first_part) == 5 and all(x in ALF for x in first_part)


def generate_key(first_part):
    if not is_valid(first_part):
        return 'Ошибка!'
    final_key = f"{first_part}-{get_part(first_part, 3, 'right')}-{get_part(first_part, 5, 'left')}"
    return final_key


def init_content(content_frame, output):
    tk.Label(content_frame, 
             text="Введите первую часть ключа:", 
             fg='black', 
             bg='white',
             font=("Arial", 11)).pack(pady=15)
    
    entry = tk.Entry(content_frame, 
                     font=("Arial", 12),
                     bg='#f0f0f0',
                     fg='black', 
                     width=30,
                     relief="solid",
                     bd=1)
    entry.pack(pady=10)

    def get_text():
        output.config(text=generate_key(entry.get()))

    button = tk.Button(content_frame, 
                       text="Генерировать ключ",
                       command=get_text,
                       bg='#4CAF50',
                       fg='black',
                       font=("Arial", 10, "bold"),
                       relief="flat",
                       padx=20,
                       pady=5,
                       cursor="hand2")
    button.pack(pady=15)


def init_frames_and_labels(root):
    frame_main = tk.Frame(root)
    frame_main.pack(fill="both", expand=True)

    set_bg_image(frame_main)

    header_frame = tk.Frame(frame_main, 
                           relief="flat", 
                           bd=1,
                           bg="white")
    header_frame.pack(side="top", fill="x", padx=20, pady=20)
    
    tk.Label(header_frame, 
             text="Генератор ключей для V-Bucks",
             bg="white",
             fg="black",
             font=("Arial", 14, "bold")).pack(pady=15)
    
    content_frame = tk.Frame(frame_main, 
                            bd=2,
                            bg="white",
                            relief="solid")
    content_frame.pack(side="top", padx=20, pady=30, ipadx=30, ipady=30)
    
    output_frame = tk.Frame(frame_main,
                           bd=1,
                           bg='white',
                           relief="solid")
    output_frame.pack(side='top', fill="x", pady=50, padx=250)
    
    output = tk.Label(output_frame, 
                      text="",
                      bg="white",
                      fg='black',
                      font=("Arial", 12, "bold"))
    output.pack(padx=10, pady=10)
    
    init_content(content_frame, output)


def init_gui():
    root = tk.Tk()
    root.geometry(f"{W}x{H}")
    root.title("Генератор ключей")
    root.resizable(False, False)
    init_frames_and_labels(root)
    return root


if __name__ == '__main__':
    root = init_gui()
    root.mainloop()