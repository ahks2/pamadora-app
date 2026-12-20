from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
tomato_png = "tomato.png"
reps = 1 
work_done = 0


# ---------------------------- TIMER RESET ------------------------------- # 
def reset():
    checkmark_text.config(text="")
    timer_text.config(text="Timer",fg=GREEN)
    canvas.itemconfig(tagOrId="count",text=f"00:00")
    global reps, work_done
    reps = 1 
    work_done = 0 

    window.after_cancel(clock)
    

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    global work_done
    work_done_check = []
    for a in range(work_done+1):
        work_done_check.append("*")
    check = "".join(work_done_check)
    work_sec = WORK_MIN*60
    shortbreak_sec = SHORT_BREAK_MIN*60
    longbreak_sec = LONG_BREAK_MIN*60
    if reps%8 ==1 or reps%8 ==3 or reps%8 ==5 or reps%8 ==7:
        timer_text.config(text="Work",fg=PINK)
        count_down(work_sec)
    elif reps%8 ==2 or reps%8 ==4 or reps%8 ==6 :
        work_done +=1
        checkmark_text.config(text=check)
        timer_text.config(text="Short Break",fg=GREEN)
        count_down(shortbreak_sec)
    elif reps%8 ==0 :
        work_done +=1
        checkmark_text.config(text=check)
        timer_text.config(text="Long Break",fg=GREEN)
        count_down(longbreak_sec)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):

        min = math.floor(count/60)
        if min < 10 :
            min = f"{0}{min}"
        sec = count%60
        if sec < 10 :
            sec = f"{0}{sec}"
        canvas.itemconfig(tagOrId="count",text=f"{min}:{sec}")
        if count>0:
            global clock
            clock = window.after(1000,count_down ,count - 1)
        elif count == 0:
            global reps
            reps += 1
            start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=46,pady=36,bg=YELLOW)


timer_text = Message(width=200,text="Timer",font=(FONT_NAME,20,"bold"),foreground=GREEN,background=YELLOW)
timer_text.grid(row=1,column=2)

canvas = Canvas(background=YELLOW,width=210,height=250,highlightthickness=0)
tomato_png = PhotoImage(file="tomato.png") ####
canvas.create_image(105,120,image=tomato_png)
canvas.create_text(105,135,text="00:00",fill="white",font=(FONT_NAME,30,"bold"),tag="count")
canvas.grid(row=2,column=2)


start_button = Button(text="Start",width=7,command=start_timer)
start_button.grid(row=3,column=1)

reset_button = Button(text="Reset",width=7,command=reset)
reset_button.grid(row=3,column=3)

checkmark_text = Message(width=500,font=(FONT_NAME,20,"bold"),foreground=GREEN,background=YELLOW)
checkmark_text.grid(row=4,column=2,)


window.mainloop()
