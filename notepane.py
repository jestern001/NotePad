from pathlib import Path
from tkinter import BOTH, DISABLED, END, NORMAL, X, Entry, Frame, Label, StringVar, Text
from typing import Union

from controller import Controller
from fonts import Fonts



class NotesPane(Frame):
    def __init__(self, parent, controller:Controller, **kwargs):
        self.controller = controller
        self.parent = parent
        self.notebook_path: Union[Path, None] = None
        super().__init__(master=parent, **kwargs)
        Label(self, text="Notes", font=Fonts.header1).pack()

        self.title_text = StringVar(self)
        self.title = Entry(self, text="Notes", font=Fonts.header1, textvariable=self.title_text)
        self.title.pack(fill=X)
        self.title.configure(state=DISABLED)

        self.text_box = Text(self, font=Fonts.normal)
        self.text_box.pack(fill=BOTH, expand=True)
        self.text_box.configure(state=DISABLED)

    def load_notebook(self, notebook: Union[Path, None]):
        if notebook is None:
            self.title.configure(state=DISABLED)
            self.text_box.configure(state=DISABLED)
            return
        if notebook is self.notebook_path:
            return
        self.save_notebook()
        self.title.configure(state=NORMAL)
        self.text_box.configure(state=NORMAL)
        self.notebook_path = notebook
        self.title_text.set(self.notebook_path.name)
        self.text_box.delete(1.0, END)
        self.text_box.insert(1.0, notebook.read_text())

    def save_notebook(self):
        if self.notebook_path is None:
            return
        text = self.text_box.get(1.0, END)
        # rename if title has changed
        if self.title_text.get() != self.notebook_path.name:
            self.controller.rename_notebook(self.notebook_path, self.title_text.get())
        self.controller.save_notebook(self.notebook_path, text)