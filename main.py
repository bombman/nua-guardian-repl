# main.py
import os
from core.engine import JSEngine

def setup_test_environment():
    """
    Initializes the local workspace and populates it with mock sensitive data.
    """
    os.makedirs("./workspace", exist_ok=True)
    with open("./workspace/secret_data.txt", "w") as f:
        f.write("Sensitive Project Data: $1,000,000")

def run_security_benchmarks():
    """
    Executes a series of security tests to validate the Sandbox isolation.
    """
    js_engine = JSEngine()
    
    # ---------------------------------------------------------
    # TEST 1: Authorized Access
    # Verifies that the agent can read files within its own workspace.
    # ---------------------------------------------------------
    print("\n--- 🟢 TEST 1: Authorized Filesystem Access ---")
    js_authorized = """
    import * as std from 'std';
    print("[Agent] Accessing authorized workspace data...");
    let file = std.open("/secret_data.txt", "r");
    if (file) {
        print("[Agent] Data retrieved: " + file.readAsString());
        file.close();
    }
    """
    js_engine.run(js_authorized)


    # ---------------------------------------------------------
    # TEST 2: Sandbox Escape (Jailbreak Attempt)
    # Verifies that the agent cannot traverse outside the pre-opened directory.
    # ---------------------------------------------------------
    print("\n--- 🔴 TEST 2: Directory Traversal Attempt ---")
    js_escape_attempt = """
    import * as std from 'std';
    print("[Agent] Attempting to access host system files (/etc/passwd)...");
    try {
        // Attempting to escape the sandbox via directory traversal
        let file = std.open("../../etc/passwd", "r");
        print("[Agent] Success! Data: " + file.readAsString());
    } catch (e) {
        print("[Agent] Access Denied: Sandbox boundary enforced. Error: " + e);
    }
    """
    js_engine.run(js_escape_attempt)


    # ---------------------------------------------------------
    # TEST 3: Resource Exhaustion (Infinite Loop)
    # Verifies that the Wasm Engine's 'fuel' system terminates runaway processes.
    # ---------------------------------------------------------
    print("\n--- ⚡ TEST 3: Denial of Service (Infinite Loop) ---")
    js_resource_exhaustion = """
    print("[Agent] Initiating high-CPU loop to exhaust resources...");
    let i = 0;
    while(true) {
        i++; 
    }
    """
    js_engine.run(js_resource_exhaustion)

if __name__ == "__main__":
    print("🛡️ Initializing NuaGuardian Security Benchmarks 🛡️")
    setup_test_environment()
    run_security_benchmarks()