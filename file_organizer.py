import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from pathlib import Path
import shutil
from datetime import datetime
from typing import Dict, List, Tuple

# Category and extension definitions
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".m4a", ".wma", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".rb", ".php", ".json"],
    "Executables": [".exe", ".msi", ".bat", ".sh", ".app"],
    "Other": []
}

class FileOrganizer:
    """File organization logic."""

    def __init__(self):
        self.source = None # Source directory
        self.destination = None # Destination directory
        self.logs = [] # Logs of operations
        self.dry_run = True # Flag for dry run mode
        self.recursive = True # Flag for recursive organization
        self.duplicate_action = "rename"  # rename, skip, replace
        self.enabled_categories = set(CATEGORIES.keys()) # Enabled categories for organization
        self.enabled_extensions = {cat: set(exts) for cat, exts in CATEGORIES.items()} # Enabled extensions for each category

    def set_paths(self, source: str, destination: str):
        """Set source and destination folders."""
        self.source = Path(source)
        self.destination = Path(destination)

        if not self.source.exists():
            raise ValueError("Source folder does not exist")
        if not self.destination.exists():
            self.destination.mkdir(parents=True, exist_ok=True)

    def scan_files(self) -> List[Path]:
        """Scan for files in source folder."""
        pattern = "**/*" if self.recursive else "*"
        files = [f for f in self.source.glob(pattern) if f.is_file()]
        return files

    def get_category(self, file_path: Path) -> str:
        """Determine file category based on extension."""
        ext = file_path.suffix.lower()

        for category, extensions in CATEGORIES.items():
            if category not in self.enabled_categories:
                continue
            if category == "Other":
                continue
            if ext in self.enabled_extensions.get(category, []):
                return category

        return "Other" if "Other" in self.enabled_categories else None

    def get_destination_path(self, file_path: Path, category: str) -> Path:
        """Get the destination path for a file."""
        if category is None:
            return None

        dest_folder = self.destination / category
        dest_folder.mkdir(parents=True, exist_ok=True)
        return dest_folder / file_path.name

    def handle_duplicate(self, dest_path: Path) -> Path:
        """Handle duplicate files based on action setting."""
        if not dest_path.exists():
            return dest_path

        if self.duplicate_action == "skip":
            return None
        elif self.duplicate_action == "replace":
            return dest_path
        else:  # rename
            stem = dest_path.stem
            suffix = dest_path.suffix
            counter = 1
            while True:
                new_name = f"{stem}_{counter}{suffix}"
                new_path = dest_path.parent / new_name
                if not new_path.exists():
                    return new_path
                counter += 1

    def organize(self) -> Tuple[int, int, int]:
        """Organize files and return (moved, skipped, errors)."""
        if self.source is None or self.destination is None:
            raise ValueError("Paths not set")

        moved = 0
        skipped = 0
        errors = 0
        files = self.scan_files()

        for file_path in files:
            try:
                category = self.get_category(file_path)

                if category is None:
                    self.logs.append(f"SKIP: {file_path.name} (category not enabled)")
                    skipped += 1
                    continue

                dest_path = self.get_destination_path(file_path, category)
                final_dest = self.handle_duplicate(dest_path)

                if final_dest is None:
                    self.logs.append(f"SKIP: {file_path.name} (duplicate)")
                    skipped += 1
                    continue

                if not self.dry_run:
                    shutil.move(str(file_path), str(final_dest))

                self.logs.append(f"MOVE: {file_path.name} -> {category}/")
                moved += 1

            except Exception as e:
                self.logs.append(f"ERROR: {file_path.name} - {str(e)}")
                errors += 1

        return moved, skipped, errors


class OrganizerGUI:
    """Graphical user interface."""
    # copilot helped me a lot with getting the gui looking good, like random padding etc

    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("900x800")
        self.organizer = FileOrganizer()
        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        """Setup tkinter styles."""
        style = ttk.Style()
        style.theme_use("clam")

    def create_widgets(self):
        """Create all GUI widgets."""
        # Path selection frame
        path_frame = ttk.LabelFrame(self.root, text="Folder Selection", padding=10)
        path_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(path_frame, text="Source Folder:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.source_var = tk.StringVar(value="No folder selected")
        ttk.Label(path_frame, textvariable=self.source_var, foreground="blue").grid(row=0, column=1, sticky="w", padx=5, pady=5)
        ttk.Button(path_frame, text="Browse", command=self.select_source).grid(row=0, column=2, padx=5)

        ttk.Label(path_frame, text="Destination Folder:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.dest_var = tk.StringVar(value="No folder selected")
        ttk.Label(path_frame, textvariable=self.dest_var, foreground="blue").grid(row=1, column=1, sticky="w", padx=5, pady=5)
        ttk.Button(path_frame, text="Browse", command=self.select_destination).grid(row=1, column=2, padx=5)

        # options frame
        options_frame = ttk.LabelFrame(self.root, text="Options", padding=10)
        options_frame.pack(fill="x", padx=10, pady=10)

        self.recursive_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Recursive (include subfolders)", variable=self.recursive_var).pack(anchor="w")

        self.dry_run_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Dry Run (preview only, don't move files)", variable=self.dry_run_var).pack(anchor="w")

        ttk.Label(options_frame, text="Duplicate Action:").pack(anchor="w", pady=(10, 5))
        self.duplicate_var = tk.StringVar(value="rename")
        for option in ["rename", "skip", "replace"]:
            ttk.Radiobutton(options_frame, text=option.capitalize(), variable=self.duplicate_var, value=option).pack(anchor="w", padx=20)

        # categories frame
        cat_frame = ttk.LabelFrame(self.root, text="Categories", padding=10)
        cat_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # scrollable frame for categories
        canvas = tk.Canvas(cat_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(cat_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        self.category_vars = {}
        for category in CATEGORIES.keys():
            self.category_vars[category] = tk.BooleanVar(value=True)
            ttk.Checkbutton(scrollable_frame, text=category, variable=self.category_vars[category]).pack(anchor="w")

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # action frame
        action_frame = ttk.Frame(self.root)
        action_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(action_frame, text="Organize Files", command=self.run_organizer).pack(side="left", padx=5)
        ttk.Button(action_frame, text="Clear Log", command=self.clear_log).pack(side="left", padx=5)
        ttk.Button(action_frame, text="Save Log", command=self.save_log).pack(side="left", padx=5)

        # log area
        log_frame = ttk.LabelFrame(self.root, text="Activity Log", padding=10)
        log_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, width=80)
        self.log_text.pack(fill="both", expand=True)

    def select_source(self):
        """Open folder dialog for source."""
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_var.set(folder)

    def select_destination(self):
        """Open folder dialog for destination."""
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.dest_var.set(folder)

    def run_organizer(self):
        """Run the file organizer."""
        source = self.source_var.get()
        destination = self.dest_var.get()

        if source == "No folder selected" or destination == "No folder selected":
            messagebox.showerror("Error", "Please select both source and destination folders")
            return

        try:
            self.organizer.set_paths(source, destination)
            self.organizer.dry_run = self.dry_run_var.get()
            self.organizer.recursive = self.recursive_var.get()
            self.organizer.duplicate_action = self.duplicate_var.get()
            self.organizer.enabled_categories = {cat for cat, var in self.category_vars.items() if var.get()}
            self.organizer.logs = []

            moved, skipped, errors = self.organizer.organize()

            self.display_logs()

            mode = "DRY RUN" if self.dry_run_var.get() else "EXECUTED"
            summary = f"\n{'='*50}\n{mode}\nMoved: {moved}, Skipped: {skipped}, Errors: {errors}\n{'='*50}\n"
            self.log_text.insert("end", summary)
            self.log_text.see("end")

            action = "would move" if self.dry_run_var.get() else "moved"
            messagebox.showinfo("Complete", f"{mode}\n\n{action} {moved} files\nSkipped {skipped} files\n{errors} errors")

        except Exception as e:
            messagebox.showerror("Error", f"Error during organization: {str(e)}")

    def display_logs(self):
        """Display organizer logs in text widget."""
        self.log_text.insert("end", f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]\n")
        for log in self.organizer.logs:
            self.log_text.insert("end", log + "\n")
        self.log_text.see("end")

    def clear_log(self):
        """Clear the log display."""
        self.log_text.delete("1.0", "end")

    def save_log(self):
        """Save log to file."""
        if not self.organizer.logs:
            messagebox.showwarning("Warning", "No logs to save")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )

        if file_path:
            try:
                with open(file_path, "w") as f:
                    f.write(f"File Organization Log - {datetime.now().isoformat()}\n")
                    f.write("="*50 + "\n")
                    for log in self.organizer.logs:
                        f.write(log + "\n")
                messagebox.showinfo("Success", "Log saved successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save log: {str(e)}")


def main():
    """Main entry point."""
    root = tk.Tk() # this is the main window, all other windows are children of this one
    app = OrganizerGUI(root) # create the GUI application
    root.mainloop() # start the GUI event loop


main()

