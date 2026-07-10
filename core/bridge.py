import subprocess
import json

class TermuxBridge:
    """
    A Python bridge to expose Termux commands as structured data for AI agents.
    """
    def execute(self, cmd):
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            return {
                "status": "success" if result.returncode == 0 else "error",
                "stdout": result.stdout.strip(),
                "stderr": result.stderr.strip(),
                "command": cmd
            }
        except Exception as e:
            return {"status": "exception", "message": str(e), "command": cmd}

    def get_battery(self):
        """Returns battery status via termux-api."""
        res = self.execute("termux-battery")
        # parsing logic would go here...
        return res

    def list_files(self, path="."):
        """List files in a directory."""
        res = self.execute(f"ls -p {path}")
        return {"status": "success", "content": res["stdout"]}

if __name__ == "__main__":
    bridge = TermuxBridge()
    print(json.dumps(bridge.list_files(), indent=2))