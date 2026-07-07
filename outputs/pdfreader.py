# 导入库：文字转语音、读取 PDF、图形界面、文件选择、多线程
import threading
from tkinter import *
from tkinter.filedialog import askopenfilename

import pyttsx3
import PyPDF2


window = Tk()
window.title("PDF朗读器")
window.geometry("300x200")

speaker = pyttsx3.init()
is_running = False


def read_pdf():
    global is_running

    book = askopenfilename(filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")])
    if not book:
        return

    pdfreader = PyPDF2.PdfReader(book)
    pages = len(pdfreader.pages)
    is_running = True

    for num in range(pages):
        if not is_running:
            break

        page = pdfreader.pages[num]
        text = page.extract_text()
        if text:
            speaker.say(text)
            speaker.runAndWait()


def start():
    thread = threading.Thread(target=read_pdf)
    thread.daemon = True
    thread.start()


def stop():
    global is_running
    is_running = False
    speaker.stop()


label = Label(window, text="PDF朗读器", font=("Arial", 16))
label.pack(pady=30)

btn_start = Button(window, text="选择文件并朗读", command=start, width=20)
btn_start.pack(pady=10)

btn_stop = Button(window, text="停止", command=stop, width=20)
btn_stop.pack(pady=10)

window.mainloop()
