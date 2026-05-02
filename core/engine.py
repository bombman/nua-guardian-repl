# core/engine.py
import os
from wasmtime import Engine, Store, Module, Linker, WasiConfig, Config, FuncType

class BaseGuardianEngine:
    """
    Base class for the WebAssembly-based execution environment.
    Provides a secure sandbox with resource limiting (fuel) and network isolation.
    """
    def __init__(self, runtime_filename: str):
        # Path configuration
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.workspace_dir = os.path.join(self.base_dir, "workspace")
        self.runtime_file = os.path.join(self.base_dir, "runtime", runtime_filename)
        
        # Engine configuration with fuel consumption enabled
        config = Config()
        config.consume_fuel = True
        self.engine = Engine(config)
        self.linker = Linker(self.engine)
        self.linker.allow_shadowing = True 
        self.linker.define_wasi()

        # Load the Wasm module (Runtime binary)
        self.module = Module.from_file(self.engine, self.runtime_file)
        self._apply_security_patches()

    def _apply_security_patches(self):
        """
        Security Patch: Block outbound network access by intercepting WASI socket calls.
        """
        def dummy_socket(*args):
            # Return standard error code for prohibited socket operations
            return 88 
            
        for imp in self.module.imports:
            if imp.module == "wasi_snapshot_preview1" and imp.name.startswith("sock_"):
                func_type = imp.type
                if isinstance(func_type, FuncType):
                    self.linker.define_func(imp.module, imp.name, func_type, dummy_socket)

    def execute_code(self, code: str, filename: str, argv_cmd: str, fuel: int = 10_000_000) -> bool:
        """
        Prepares the workspace and executes the code within the sandbox.
        """
        # 1. Write source code to the restricted workspace
        script_path = os.path.join(self.workspace_dir, filename)
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(code)

        # 2. Initialize Store and set resource limits
        store = Store(self.engine)
        store.set_fuel(fuel) 
        
        # 3. Configure WASI: Inherit I/O and restrict filesystem access
        wasi = WasiConfig()
        wasi.inherit_stdout() 
        wasi.inherit_stderr()
        # Pre-open the workspace directory as the root within the sandbox
        wasi.preopen_dir(self.workspace_dir, "/") 
        
        wasi.argv = (argv_cmd, f"/{filename}") 
        store.set_wasi(wasi)

        # 4. Instantiate and execute the module entry point
        try:
            instance = self.linker.instantiate(store, self.module)
            start = instance.exports(store)["_start"]
            start(store)
            return True
        except Exception as e:
            self._handle_runtime_error(e)
            return False

    def _handle_runtime_error(self, e: Exception):
        """Standardized error handling for the execution lifecycle."""
        error_msg = str(e).lower()
        if "fuel" in error_msg:
            print(f"🛑 NuaGuardian: Execution Terminated - Out of Fuel (Instruction Limit Exceeded)")
        else:
            print(f"⚠️ NuaGuardian: Runtime Error - {str(e)}")


# =================================================================
# Specialized Language Engines
# =================================================================

class JSEngine(BaseGuardianEngine):
    """Engine implementation for JavaScript execution via QuickJS Wasm."""
    def __init__(self):
        super().__init__("wasmedge_quickjs.wasm")
        
    def run(self, js_code: str) -> bool:
        return self.execute_code(js_code, "runner.js", "wasmedge_quickjs")


class PythonEngine(BaseGuardianEngine):
    """Engine implementation for Python 3.12 execution."""
    def __init__(self):
        super().__init__("python-3.12.0.wasm")
        
    def run(self, py_code: str) -> bool:
        # Higher fuel limit required for Python runtime overhead during initialization
        return self.execute_code(py_code, "runner.py", "python", fuel=500_000_000)