from pathlib import Path
from tkinter import BOTH, DISABLED, END, X, Button, Entry, StringVar, Text, Tk, Frame, Label, NORMAL
from typing import List, Union


class Fonts:
    header1 = ("Arial", 24)
    header2 = ("Arial", 18)
    list = ("Arial", 18)
    normal = ("Arial", 18)


class NavPane(Frame):
    def __init__(self, parent, main:'App'=None, **kwargs):
        if main is None:
            main = parent
        self.main = main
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
            font=self.main.fonts.header1
        ).grid(row=0,sticky="w")
        Button(
            self, 
            text="New", 
            font=self.main.fonts.list, 
            anchor="w", 
            command=self.add_notebook
        ).grid(row=1, sticky="ew", columnspan=2)
        for i, notebook in enumerate(self.main.get_notebooks()):
            Button(
                self, 
                text=notebook.name, 
                font=self.main.fonts.list, 
                anchor="w",
                command=lambda name=notebook.name: self.load_notebook(name)
            ).grid(row=i+2, column=0, sticky="ew")
            Button(
                self, 
                text="Del", 
                font=self.main.fonts.list, 
                anchor="w",
                command=lambda name=notebook.name: self.remove_notebook(name)
            ).grid(row=i+2, column=1, sticky="ew")
    
    def add_notebook(self):
        self.load_menu()
        new_notebook = self.main.add_notebook()
        new_notebook.write_text("test")
    
    def remove_notebook(self, notebook_name: str):
        self.main.remove_notebook(notebook_name)
        self.load_menu()
    
    def load_notebook(self, notebook_name: str):
        self.main.load_notebook(notebook_name)


class NotesPane(Frame):
    def __init__(self, parent, main:'App'=None, **kwargs):
        if main is None:
            main = parent
        self.main = main
        self.parent = parent
        self.notebook_path: Union[Path, None] = None
        super().__init__(master=parent, **kwargs)
        Label(self, text="Notes", font=main.fonts.header1).pack()

        self.title_text = StringVar(self)
        self.title = Entry(self, text="Notes", font=main.fonts.header1, textvariable=self.title_text)
        self.title.pack(fill=X)
        self.title.configure(state=DISABLED)

        self.text_box = Text(self, font=self.main.fonts.normal)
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
        self.main.save_notebook(self.notebook_path, text)


class App(Tk):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.fonts = Fonts
        self.notebooks_path = Path.home().joinpath('Notebooks')
        self.maximize()
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=6)
        self.rowconfigure(0, weight=1)
        self.nav_pane = NavPane(
            self,
            highlightbackground="blue", 
            highlightthickness=1
        )
        self.nav_pane.grid(row=0, column=0, sticky="news")
        self.notes_pane = NotesPane(
            self,
            highlightbackground="blue", 
            highlightthickness=1
        )
        self.notes_pane.grid(row=0, column=1, sticky="news")
        self.protocol("WM_DELETE_WINDOW", self.close)

    def close(self):
        current_notebook = self.notes_pane.save_notebook()
        self.destroy()
    
    def add_notebook(self) -> Path:
        notebooks = self.get_notebooks()
        notebook_names = [notebook.name for notebook in notebooks]
        new_notebook_name = "new-notebook.txt"
        if new_notebook_name in notebook_names:
            stem = Path(new_notebook_name).stem
            ext = Path(new_notebook_name).suffix
            i=0
            while f"{stem}({i}){ext}" in notebook_names:
                i += 1
            new_notebook_name = f"{stem}({i}){ext}"
        return self.notebooks_path.joinpath(new_notebook_name)
    
    def remove_notebook(self, notebook_name: str) -> None:
        self.notebooks_path.joinpath(notebook_name).unlink()
    
    def maximize(self):
        self.attributes('-zoomed', True)

    def get_notebooks(self) -> List[Path]:
        self.notebooks_path.mkdir(exist_ok=True)
        return list(self.notebooks_path.iterdir())
    
    def load_notebook(self, notebook_name: str):
        notebook_path = self.notebooks_path.joinpath(notebook_name)
        self.notes_pane.load_notebook(notebook_path)
    
    def save_notebook(self, notebook_path: Path, text: str):
        notebook_path.write_text(text)

    def run(self):
        self.mainloop()


if __name__ == "__main__":
    app = App()
    app.run()