class ReadQuery:
    filepath: str
    
    def __init__(self):
        pass
    
    def read(self,filepath):
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        return content.strip()
    
