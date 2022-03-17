
    
from pathlib import Path
from typing import List


class Controller:
    def __init__(self):
        self.notebooks_path = Path.home().joinpath('Notebooks')

    def _get_unique_name(self, name: str):
        notebooks = self.get_notebooks()
        notebook_names = [notebook.name for notebook in notebooks]
        if name in notebook_names:
            stem = Path(name).stem
            ext = Path(name).suffix
            i=0
            while f"{stem}({i}){ext}" in notebook_names:
                i += 1
            name = f"{stem}({i}){ext}"
        return name

    def add_notebook(self) -> Path:
        name = self._get_unique_name("new-notebook.txt")
        return self.notebooks_path.joinpath(name)
    
    def remove_notebook(self, notebook_name: str) -> None:
        self.notebooks_path.joinpath(notebook_name).unlink()

    def get_notebooks(self) -> List[Path]:
        self.notebooks_path.mkdir(exist_ok=True)
        return list(self.notebooks_path.iterdir())
    
    def load_notebook(self, notebook_name: str):
        notebook_path = self.notebooks_path.joinpath(notebook_name)
        self.notes_pane.load_notebook(notebook_path)
    
    def save_notebook(self, notebook_path: Path, text: str):
        notebook_path.write_text(text)
    
    def rename_notebook(self, notebook_path: Path, new_name: str):
        new_name = self._get_unique_name(new_name)
        notebook_path.rename(new_name)