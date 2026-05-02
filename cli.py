# cli.py
import sys
from core.engine import JSEngine, PythonEngine

def start_repl():
    """
    Entry point for the NuaGuardian Multi-Language REPL.
    Allows users to select a specific execution environment.
    """
    print("🛡️ NuaGuardian Multi-Language REPL 🛡️")
    print("Available Engines:")
    print("1. JavaScript (QuickJS)")
    print("2. Python (CPython 3.12)")
    
    choice = input("Select Engine (1/2): ").strip()
    
    if choice == '1':
        engine = JSEngine()
        prompt = "nua-js> "
        print("\n🟢 Switched to JavaScript Mode (Type 'exit' to quit)")
    elif choice == '2':
        engine = PythonEngine()
        prompt = "nua-py> "
        print("\n🐍 Switched to Python Mode (Type 'exit' to quit)")
    else:
        print("Invalid selection. Terminating process.")
        sys.exit(1)

    print("-" * 50)

    # Main REPL Loop
    while True:
        try:
            user_input = input(prompt)
            
            # Exit conditions
            if user_input.strip().lower() in ['exit', 'quit']:
                print("Exiting NuaGuardian REPL...")
                break
            
            if not user_input.strip():
                continue
            
            # Dispatch to the selected Wasm Engine
            engine.run(user_input)
            
        except KeyboardInterrupt:
            print("\nInterrupted. (Type 'exit' to quit)")
        except EOFError:
            break

if __name__ == "__main__":
    start_repl()