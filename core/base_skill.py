from abc import ABC, abstractmethod
import subprocess
import json
from typing import Any, Dict

class BaseSkill(ABC):
    """
    Base class for all professional Termux skills. 
    Standardizes the execution interface for agentic orchestration.
    """
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def execute(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        The primary execution entry point for the agent.
        Args:
            prompt: The semantic instruction from the agent.
            **kwargs: Additional parameters.
        Returns:
            A dictionary containing 'status', 'data', and any 'error'.
        """
        pass

    def _run_cmd(self, cmd: str) -> Dict[str, Any]:
        """Low-level helper for shell execution."""
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            return {
                "status": "success" if result.returncode == 0 else "error",
                "stdout": result.stdout.strip(),
                "stderr": result.stderr.strip()
            }
        except Exception as e:
            return {"status": "exception", "message": str(e)}