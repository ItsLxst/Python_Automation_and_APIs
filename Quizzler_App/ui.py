from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"
FONT = ("Arial",20,"italic")

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain

        self.window = Tk()
        self.window.title("Quizzy")
        self.window.config(padx=20, pady=20,bg=THEME_COLOR)

        self.correct_img = PhotoImage(file="./images/true.png")
        self.wrong_img = PhotoImage(file="./images/false.png")

        self.correct = Button(image=self.correct_img, highlightthickness=0,command=self.correct_pressed)
        self.correct.grid(row=2,column=0)

        self.wrong = Button(image=self.wrong_img, highlightthickness=0,command=self.wrong_pressed)
        self.wrong.grid(row=2,column=1)

        self.question_canvas = Canvas(height=250,width=300,bg="white")
        self.text = self.question_canvas.create_text(150,125,width=280,text="Placeholder for now.",font=FONT,fill=THEME_COLOR)
        self.question_canvas.grid(row=1,column=0,columnspan=2,pady=50)

        self.score_label = Label(text=f"Score: ",bg=THEME_COLOR,fg="white")
        self.score_label.grid(row=0,column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.question_canvas.config(bg="white")
        if self.quiz.still_has_question():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.question_canvas.itemconfig(self.text, text=q_text)
        else:
            self.question_canvas.itemconfig(self.text, text="You've reached the end of the quiz.")
            self.correct.config(state="disabled")
            self.wrong.config(state="disabled")

    def correct_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))
    def wrong_pressed(self):
        self.give_feedback(self.quiz.check_answer("False"))

    def give_feedback(self,is_right):
        if is_right:
            self.question_canvas.config(bg="green")
        else:
            self.question_canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)