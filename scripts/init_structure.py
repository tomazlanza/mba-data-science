"""
Create the project folder structure.

Lives in scripts/ and treats the nearest parent folder containing '.git' as the project root.
"""

from pathlib import Path  # pathlib allows cross-platform usage


class GitFolderNotFoundError(Exception):
    """No Git folder found in parent folders."""


SUBFOLDERS: tuple[str, ...] = (
    "data/raw",
    "data/interim",
    "data/processed",
    "data/external",
    "docs",
    "models",
    "references",
    "reports/figures",
    "src/mba_tcc",
    "tests",
    "scripts",
)  # from Cookiecutter DS


def create_subfolders(root: Path, subfolders: tuple[str, ...] = SUBFOLDERS) -> None:
    """
    Create each subfolder (with .gitkeep) under given root; existing ones are kept.
    """

    for folder in subfolders:
        folder_path: Path = root / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"Ready: {folder_path}")

        gitkeep_path: Path = folder_path / ".gitkeep"
        gitkeep_path.touch(exist_ok=True)


def main() -> None:

    script_path: Path = Path(__file__).resolve()

    for folder in script_path.parents:
        if (folder / ".git").exists():
            root_path: Path = folder
            print(f"Chosen root: {root_path}")
            break
    else:
        raise GitFolderNotFoundError(
            f"No .git folder above {script_path}. Run 'git init' in the project root."
        )

    create_subfolders(root=root_path)
    print("Subfolders are ready.")


if __name__ == "__main__":
    main()
