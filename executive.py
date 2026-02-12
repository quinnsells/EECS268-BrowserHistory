from browser import BrowserHistory

class Executive:

    def __init__(self, filename):
        self.filename = filename
        self.browser = BrowserHistory()
    
    def run(self):
        with open(self.filename, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue  
                
                if line.startswith("NAVIGATE "):
                    url = line[len("NAVIGATE "):].strip()
                    self.browser.navigate_to(url)
                elif line == "BACK":
                    self.browser.back()
                elif line == "FORWARD":
                    self.browser.forward()
                elif line == "HISTORY":
                    print(self.browser.history(), end="") 
                else:
                    print(f"Unrecognized command: {line}")