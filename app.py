from tkinter import Tk

from controller import Controller
from navpane import NavPane
from notepane import NotesPane


class Window(Tk):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.maximize()
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=6)
        self.rowconfigure(0, weight=1)
        controller = Controller()
        self.nav_pane = NavPane(
            self,
            controller=controller,
            highlightbackground="blue", 
            highlightthickness=1
        )
        self.nav_pane.grid(row=0, column=0, sticky="news")
        self.notes_pane = NotesPane(
            self,
            controller=controller,
            highlightbackground="blue", 
            highlightthickness=1
        )
        self.notes_pane.grid(row=0, column=1, sticky="news")
        self.protocol("WM_DELETE_WINDOW", self.close)
    
    def maximize(self):
        self.attributes('-zoomed', True)

    def close(self):
        current_notebook = self.notes_pane.save_notebook()
        self.destroy()

    def run(self):
        self.mainloop()
