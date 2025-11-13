import json

class FileEndler:
    def __init__(self):
        self.file_path = 'C:\\Users\\Yosef\PycharmProjects\\week_4_servers\\data\\.names.txt'
   
    def load_data(self):
        with open(self.file_path,'r+') as f:
            return json.load(f)

    def seve_data(self,data):
        with open(self.file_path,'w') as f:
            json.dump(data,f)       