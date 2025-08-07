class SQLReader():
    path = str

    def __init__(self, path):
        self.path = path
        

    def query_reader(self):
        with open(self.path, 'r') as sqlfile:
            data = sqlfile.read()
            return data.strip()
