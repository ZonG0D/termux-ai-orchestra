import subprocess
from typing import Any, Dict

class StorageSkill:
    """Professional skill for advanced Android storage management."""
    def __init__(self):
        self.name = "storage"
        self.description = "Manages files in Termux home and Android shared Scoped Storage."

    def list_shared_files(self, pattern: str = "*") -> Dict[str, Any]:
        """Lists files in the common 'Downloads' directory."""
        # In Termux, /sdcard is usually symlinked to/accessible via /storage/emulated/0
        res = subprocess.run("ls -F /sdcard/Download/ | grep '\"" + pattern + "\"'", shell=True, capture_output=True, text=True)
        return {"status": "success", "data": res.stdout}

    def write_file_to_downloads(self, filename: str, content: str) -> Dict[str, Any]:
        """Writes a file directly to the Android Downloads folder."""
        path = f"/sdcard/Download/{filename}"
        with open(path, 'w') as f:
            f.write(content)
        return {"status": "success", "path": path}

    def search_in_storage(self, query: str) -> Dict[str, Any]:
        """Searches for text content within files in Downloads."""
        # Use 'grep' (requires termux-tools usually) to find string pattern
        res = subprocess.run(f"grep -r '{query}' /sdcard/Download/", shell=True, capture_output=True, text=True)
        return {"status": "success", "matches": res.stdout}