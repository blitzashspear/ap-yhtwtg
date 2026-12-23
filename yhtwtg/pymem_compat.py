# pymem only supports Windows (it wraps kernel32/psapi). Under Proton/Wine on Linux
# the game still shows up as TheGame.exe, and PyMemoryEditor can read/write its
# memory just fine. PyMemoryEditor ships with Archipelago, so this module maps a
# subset of pymem's API onto it for non-Windows platforms.

class PyMemCompat:
    process_name: str
    base_address: int

    def __init__(self, process_name: str):
        try:
            from PyMemoryEditor import OpenProcess
        except ImportError as e:
            raise ImportError("PyMemoryEditor is required on Linux/macOS. It comes bundled with Archipelago, "
                              "but if you are running from source, install it with: pip install PyMemoryEditor") from e

        self.process_name = process_name
        self._process = OpenProcess(name=process_name)

        target = process_name.lower()
        for module in self._process.get_modules():
            name = module.name.lower()
            if name == target or name.endswith("/" + target) or name.endswith("\\" + target):
                self.base_address = module.base_address
                break
        else:
            self._process.close()
            raise RuntimeError(f"Could not find module {process_name!r} in the opened process")

    def read_int(self, address: int) -> int:
        return self._process.read_int(address)

    def read_uint(self, address: int) -> int:
        return self._process.read_uint(address)

    def read_uchar(self, address: int) -> int:
        return self._process.read_uchar(address)

    def read_float(self, address: int) -> float:
        return self._process.read_float(address)

    def read_string(self, address: int, byte_count: int = 50) -> str:
        return self._process.read_string(address, byte_count)

    def write_int(self, address: int, value: int) -> int:
        return self._process.write_int(address, value)

    def write_uchar(self, address: int, value: int) -> int:
        return self._process.write_uchar(address, value)

    def write_float(self, address: int, value: float) -> float:
        return self._process.write_float(address, value)
