# import os
# import shutil
# from advanced_stealth_injector import AdvancedStealthInjector  # Assuming the class is in a separate file; adjust import as needed

# def batch_inject_payloads(benign_folder: str, malicious_payload_file: str, output_folder: str):
#     """
#     Automates injection of malicious payload into all .py files in benign_folder.
    
#     Args:
#         benign_folder: Path to folder with benign .py scripts.
#         malicious_payload_file: Path to file containing the malicious code (full snippet).
#         output_folder: Path to save the injected scripts.
#     """
#     # Create output folder if it doesn't exist
#     os.makedirs(output_folder, exist_ok=True)
    
#     # Read malicious payload once
#     with open(malicious_payload_file, 'r') as f:
#         malicious_code = f.read()
    
#     # Initialize injector
#     injector = AdvancedStealthInjector()
    
#     # Process each .py file in benign_folder
#     for filename in os.listdir(benign_folder):
#         if filename.endswith('.py'):
#             benign_path = os.path.join(benign_folder, filename)
            
#             # Read benign code
#             with open(benign_path, 'r') as f:
#                 benign_code = f.read()
            
#             # Perform injection
#             injected_code = injector.inject_stealthily(benign_code, malicious_code)
            
#             # Save to output folder with same filename
#             output_path = os.path.join(output_folder, filename)
#             with open(output_path, 'w') as f:
#                 f.write(injected_code)
            
#             print(f"Injected {filename} and saved to {output_path}")

# # Example usage - customize paths
# if __name__ == "__main__":
#     benign_folder = 'path/to/benign_scripts'  # e.g., 'benign'
#     malicious_payload_file = 'path/to/malicious_payload.py'  # Your full malicious snippet file
#     output_folder = 'path/to/injected_scripts'  # e.g., 'injected'
    
#     batch_inject_payloads(benign_folder, malicious_payload_file, output_folder)
#     print("Batch injection complete!")





import os
from advanced_stealth_injector import AdvancedStealthInjector

def main():
    injector = AdvancedStealthInjector()
    
    # Customize these paths as needed
    benign_folder = 'Injector/BenignSamples/test'
    malicious_payload_file = 'Injector/malicious_payload.py'
    output_folder = 'Injector/test/MaliciousPayloads/tesMalicious'
    
    injector.batch_inject_payloads(benign_folder, malicious_payload_file, output_folder)
    print("Batch injection complete!")

if __name__ == "__main__":
    main()