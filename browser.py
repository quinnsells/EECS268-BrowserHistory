from linkedlist import LinkedList

class BrowserHistory:

    def __init__(self):
        self._history = LinkedList()  
        self._current_index = -1       
    
    def navigate_to(self, url):
        if self._current_index == -1:
            self._history.insert(0, url)
            self._current_index = 0
            return
        
        while self._history.length() > self._current_index + 1:
            self._history.remove(self._current_index + 1)
        
        self._history.insert(self._history.length(), url)
        
        self._current_index = self._history.length() - 1
    
    def back(self):

        if self._current_index > 0:
            self._current_index -= 1
    
    def forward(self):
        if self._current_index < self._history.length() - 1:
            self._current_index += 1
    
    def history(self):
        if self._history.length() == 0:
            return ("Oldest\n===========\n[No history]\nNewest\n")
        
        lines = []
        lines.append("Oldest")
        lines.append("===========")
        
        for i in range(self._history.length()):
            url = self._history.get(i)
            if i == self._current_index:
                url += "    <=current"
            lines.append(url)
        
        lines.append("Newest\n")  
        
        return "\n".join(lines)


