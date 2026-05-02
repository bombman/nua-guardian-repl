# NuaGuardian-REPL 🛡️

NuaGuardian is a lightweight, secure execution sandbox designed for AI Agents. By leveraging **WebAssembly (WASM)** and **WASI**, it creates a "glass vault" environment—allowing agents to run untrusted code with near-native speed while ensuring the host system remains completely isolated.

Unlike traditional Docker containers, NuaGuardian starts instantly and consumes minimal resources, making it ideal for edge computing and real-time agentic workflows.

---

## 🏛️ Project Roadmap

### Phase 1: The Secure Vault (Foundation) 🏗️
*Focus: Establishing the physical isolation and resource constraints.*
*   **Sprint 1: WASI Workspace Jail**
    *   Integrate `wasmtime` as the primary execution engine.
    *   Implement Directory Mapping: Restrict the Agent's view so `./workspace` appears as the Root (`/`).
    *   **Status:** Agent cannot escape to the host filesystem.
*   **Sprint 2: Resource Metering**
    *   Implement the **Fuel Tank** system to cap CPU instruction cycles.
    *   Configure memory boundaries to prevent Denial of Service (DoS) attacks.

### Phase 2: The Power Bridge (Library Support) 🌉
*Focus: Enabling heavy-duty data science within a restricted environment.*
*   **Sprint 3: Safe-Wrapper API**
    *   Develop "Host Functions" to allow the sandbox to call specific native Python functions securely.
*   **Sprint 4: Data Serialization Layer**
    *   Optimize data exchange (DataFrames/Tensors) between Host and Sandbox using Shared Memory or JSON.

### Phase 3: The Stateful REPL (Agent Memory) 🔄
*Focus: Providing continuity for complex, multi-step tasks.*
*   **Sprint 5: Persistent Store Management**
    *   Modify `wasmtime.Store` lifecycle to preserve variable states across execution cycles.
*   **Sprint 6: Interactive Terminal Interface**
    *   A robust CLI supporting multiple runtimes (Python/JS) for live testing.

### Phase 4: DSPy Integration & Ecosystem 🚀
*Focus: Seamless integration with modern AI frameworks.*
*   **Sprint 7: DSPy Tooling & Adapter**
    *   Create a `@dspy.tool` wrapper to allow DSPy to execute code safely with auto-retry logic.
*   **Sprint 8: Distribution**
    *   Pip-ready installation and standardized API for production deployment.

---

## 💡 Why NuaGuardian?

| Feature | NuaGuardian (WASM) | Docker |
| :--- | :--- | :--- |
| **Startup Time** | Milliseconds | Seconds |
| **Footprint** | A few MBs | Hundreds of MBs / GBs |
| **Isolation** | Hardware-level (Wasmtime) | OS-level (Cgroups/Namespaces) |
| **Complexity** | No Daemon required | Requires Docker Engine |

---

## 🛠️ Installation

### Prerequisites
*   Python 3.10+
*   Wasmtime-py

### Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/bombman/nua-guardian-repl.git](https://github.com/bombman/nua-guardian-repl.git)
   cd nua-guardian-repl
2. Install dependencies: pip install wasmtime
3. Directory structure:
   /runtime (Store .wasm files here)
   /workspace (The sandbox filesystem)

 ##  🚀 Quick Start
Run Security Benchmarks
Verify the jailbreak protection and resource limiting:
1. Run Benchmarks: `python main.py`
2. Start REPL: `python cli.py`

## 📜 License
Licensed under the Apache License, Version 2.0.