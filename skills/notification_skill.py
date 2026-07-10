import subprocess
from typing import Any, Dict

class NotificationSkill:
    """Professional skill for intercepting and reading mobile notifications."""
    def __init__(self):
        self.name = "notifications"
        self.description = "Intercepts system notifications to provide context for AI agents (SMS, WhatsApp, etc.)."

    def list_active_notifications(self) -> Dict[str, Any]:
        """Fetches all active notifications via termux-api."""
        # Requires termux-notification-list from termux-api package
        res = subprocess.run(["termux-notification-list"], capture_output=True, text=True)
        if res.returncode == 0:
            try:
                data = [item for item in res.stdout.split('\n') if item] # Simple split
                return {"status": "success", "notifications": data}
            except Exception as e:
                return {"status": "error", "message": str(e)}
        return {"status": "error", "message": "termux-notification-list not available. Ensure termux-api is fully installed and permissions granted."}

    def clear_all_notifications(self) -> Dict[str, Any]:
        """Wipes the notification tray."""
        res = subprocess.run(["termux-notification-clear"], capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}