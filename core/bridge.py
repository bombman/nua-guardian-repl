# core/bridge.py

class SafeBridge:
    """
    Acts as the communication layer between the Host system and the Wasm Sandbox.
    Designed to facilitate data exchange and library orchestration.
    """
    def __init__(self):
        # TODO: Implement Pandas and PyTorch orchestration in Sprint 2
        self.capabilities = []

    def get_info(self) -> str:
        """
        Returns the current status and initialized capabilities of the bridge.
        """
        if not self.capabilities:
            return "Bridge is operational. Status: Awaiting capabilities registration."
        
        return f"Bridge is operational. Active capabilities: {', '.join(self.capabilities)}"