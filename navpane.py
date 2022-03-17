from tkinter import Button, Frame, Label

from controller import Controller
from fonts import Fonts



class NavPane(Frame):
    def __init__(self, parent, controller:Controller, **kwargs):
        self.controller = controller
        self.parent = parent
        super().__init__(master=parent, **kwargs)
        self.columnconfigure(0, weight=1)
        self.load_menu()
    
    def clear(self):
        for child in self.winfo_children():
            child.destroy()

    def load_menu(self):
        self.clear()
        Label(
            self, 
            text="Nav", 
            font=Fonts.header1
        ).grid(row=0,sticky="w")
        Button(
            self, 
            text="New", 
            font=Fonts.list, 
            anchor="w", 
            command=self.add_notebook
        ).grid(row=1, sticky="ew", columnspan=2)
        for i, notebook in enumerate(self.controller.get_notebooks()):
            Button(
                self, 
                text=notebook.name, 
                font=Fonts.list, 
                anchor="w",
                command=lambda name=notebook.name: self.load_notebook(name)
            ).grid(row=i+2, column=0, sticky="ew")
            Button(
                self, 
                text="Del", 
                font=Fonts.list, 
                anchor="w",
                command=lambda name=notebook.name: self.remove_notebook(name)
            ).grid(row=i+2, column=1, sticky="ew")
    
    def add_notebook(self):
        new_notebook = self.controller.add_notebook()
        new_notebook.write_text("")
        self.load_menu()
    
    def remove_notebook(self, notebook_name: str):
        self.controller.remove_notebook(notebook_name)
        self.load_menu()
    
    def load_notebook(self, notebook_name: str):
        self.controller.load_notebook(notebook_name)

