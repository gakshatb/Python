import webbrowser
import time

def solve_treasure_map():
    # The codes from your file 'mytreasure.txt'
    codes = [
        "CH9F2222+22", # Top-Left (approx)
    ]
    
    print("[*] These are Google Plus Codes. Let's see where they point!")
    print("[*] Opening maps in your browser...\n")
    
    base_url = "https://www.google.com/maps/place/"
    
    for code in codes:
        # We replace the '+' with '%2B' for the URL just to be safe, 
        # though Google usually handles the '+' fine.
        url_code = code.replace("+", "%2B")
        full_url = f"{base_url}{url_code}"
        
        print(f" -> Opening: {code}")
        webbrowser.open(full_url)
        
if __name__ == "__main__":
    solve_treasure_map()