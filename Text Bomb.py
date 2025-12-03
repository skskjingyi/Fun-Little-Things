import tkinter as tk
import random
import threading
import time

exit_event = threading.Event()


def close_all_windows():
    exit_event.set()

def show_warm_tip():

    window = tk.Tk()
    screen_w = window.winfo_screenwidth()
    screen_h = window.winfo_screenheight()
    window_width = 250
    window_height = 60

    x = random.randrange(0, screen_w-window_width)
    y = random.randrange(0, screen_h-window_height)

    window.title("宝宝")
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    tips = ['我想你了', '今天过的开心嘛', '期待和你见面','顺顺利利','早点休息', '♡']
    tip = random.choice(tips)

    bg_colors = ['pink', 'lightskyblue','lavender','lavenderblush','plum', 'lightcyan', 'mistyrose']
    bg = random.choice(bg_colors)

    tk.Label(window, text=tip, bg=bg, font=('微软雅黑',14), width=30, height=3).pack()

    window.attributes('-topmost', True)
    window.protocol("WM_DELETE_WINDOW", close_all_windows)
    
    def check_exit():
        if exit_event.is_set():
            window.destroy()
        else:
            window.after(100, check_exit)
            
    check_exit()
    window.mainloop()

threads=[]

for i in range(50):
    t = threading.Thread(target=show_warm_tip)
    threads.append(t)
    time.sleep(0.005)
    t.start()