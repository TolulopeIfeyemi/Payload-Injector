import os
import sys

def malicious_function():
    # This is a simulated malicious action
    print("Simulating malicious activity")
    # In a real scenario, this might do something harmful
    return "Activity completed"

# Execute the malicious function when imported
malicious_function()