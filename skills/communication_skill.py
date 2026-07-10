import subprocess
from typing import Any, Dict

class CommunicationSkill:
    """Professional skill for managing mobile communications."""
    def __init__(self):
        self.name = "communication"
        self.description = "Handles SMS/MMS and system notifications at the protocol level."

    def send_sms(self, number: str, message: str) -> Dict[str, Any]:
        """Sends an SMS via termux-sms-send."""
        import quote # Assuming availability or manual escaping logic required
        from html import escape
        # For real implementation we'd need proper escaping. 
        # Using simple string format for this proto scaffold.
        cmd = f"termux-sms-send -n {number} \"{escape(message)}\""
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}

    def send_intent(self, action: str, data: str = "") -> Dict[str, Any]:
        """Triggers arbitrary Android intents via termux-action or am."""
        cmd = f"am start -a {action} -d {data}" if data else f"am start -a {action}"
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}

    def open_url(self, url: str) -> Dict[str, Any]:
        """Opens a URL in the default Android browser."""
        res = subprocess.run(f"termux-open-url {url}", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}