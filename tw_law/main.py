import os
import sys
from dotenv import load_dotenv
from .agent import agent

def main():
    """
    Main entry point for CLI testing.
    """
    # Load environment variables (e.g., GOOGLE_API_KEY)
    load_dotenv()
    
    if "GOOGLE_API_KEY" not in os.environ:
        print("Error: GOOGLE_API_KEY environment variable not set.")
        sys.exit(1)
        
    print("🤖 Taiwan Law Assistant (CLI Mode)")
    print("Type 'exit' to quit.\n")
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
                
            response = agent.generate_response(user_input)
            print(f"Agent: {response}\n")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
