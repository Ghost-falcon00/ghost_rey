import subprocess
import os
from typing import Literal

CORE_TYPE = Literal["xray", "sing-box"]

class CoreManager:
    def __init__(self, core_type: CORE_TYPE):
        self.core_type = core_type
        # In Docker, these paths will be fixed. On local dev, distinct.
        self.bin_path = f"/usr/local/bin/{core_type}" if os.name != 'nt' else f"bin/{core_type}.exe"
        self.config_path = f"/etc/{core_type}/config.json" if os.name != 'nt' else f"core/{core_type}_config.json"

    def restart(self) -> bool:
        """Restarts the service via systemctl or Docker command"""
        try:
            # For now assuming systemd or docker exec
            # Implementation will vary based on deployment
            if os.path.exists("/usr/bin/systemctl"):
                subprocess.run(["systemctl", "restart", self.core_type], check=True)
            else:
                # Docker restart logic or mockup for windows dev
                print(f"Mock restart: {self.core_type}")
            return True
        except Exception as e:
            print(f"Failed to restart {self.core_type}: {e}")
            return False

    def validate_config(self, config_content: str) -> bool:
        """Writes temp config and tests it with binary -test flag"""
        # Todo: Implement validation logic
        return True
