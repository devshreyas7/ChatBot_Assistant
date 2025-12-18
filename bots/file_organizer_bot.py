from pathlib import Path
import shutil

class FileOrganizerBot:
    # Define file size thresholds for categorization
    SIZE_BUCKETS = {
        "small": (0, 1 * 1024 * 1024),               # 0 - 1MB
        "medium": (1 * 1024 * 1024, 10 * 1024 * 1024), # 1MB - 10MB
        "large": (10 * 1024 * 1024, float("inf"))     # > 10MB
    }

    def resolve_conflict(self, dest: Path) -> Path:
        """
        Prevents overwriting files.
        If 'file.txt' exists, it returns 'file_1.txt'.
        """
        if not dest.exists():
            return dest
        stem = dest.stem
        suffix = dest.suffix
        parent = dest.parent
        i = 1
        while True:
            candidate = parent / f"{stem}_{i}{suffix}"
            if not candidate.exists():
                return candidate
            i += 1

    def ensure_dir(self, d: Path):
        d.mkdir(parents=True, exist_ok=True)

    def classify_by_extension(self, file: Path) -> str:
        """Determines folder name based on file extension."""
        ext = file.suffix.lower().lstrip(".")
        if not ext:
            return "no_extension"

        # Categorization sets
        IMAGES = {"jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "heic"}
        VIDEOS = {"mp4", "mkv", "mov", "avi", "webm"}
        AUDIO = {"mp3", "wav", "flac", "aac", "ogg"}
        DOCS = {"pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "txt", "md", "rtf"}
        ARCHIVES = {"zip", "rar", "7z", "tar", "gz"}
        CODE = {"py", "js", "java", "c", "cpp", "cs", "html", "css", "ts", "go", "rs"}

        if ext in IMAGES: return f"images/{ext}"
        if ext in VIDEOS: return f"videos/{ext}"
        if ext in AUDIO: return f"audio/{ext}"
        if ext in DOCS: return f"documents/{ext}"
        if ext in ARCHIVES: return f"archives/{ext}"
        if ext in CODE: return f"code/{ext}"

        return ext

    def classify_by_size(self, file: Path) -> str:
        size = file.stat().st_size
        for name, (low, high) in self.SIZE_BUCKETS.items():
            if low <= size < high:
                return name
        return "unknown_size"

    def organize(self, folder_path: str, mode: str = "type") -> str:
        """Main logic: iterates through files and moves them."""
        folder = Path(folder_path)

        if not folder.exists():
            return "❌ Folder does not exist."

        for file in folder.iterdir():
            if file.is_file():
                # Determine destination folder
                if mode == "type":
                    subfolder = self.classify_by_extension(file)
                elif mode == "size":
                    subfolder = self.classify_by_size(file)
                else:
                    return "❌ Invalid mode."

                dest_dir = folder / subfolder
                self.ensure_dir(dest_dir)

                # Move file with conflict resolution
                dest_file = self.resolve_conflict(dest_dir / file.name)
                shutil.move(str(file), str(dest_file))

        return "✅ Files organized successfully."