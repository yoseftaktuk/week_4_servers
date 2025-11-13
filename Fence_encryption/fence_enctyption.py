

class Fence:
    
    def removal_of_spaces(self,data):
        new_data = []
        data.strip('')
        for letter in data:
            if letter == ' ':
                continue
            else:
                new_data.append(letter) 
        return new_data

    def encryption(self,data: str):
        encrypted_text = ''
        new_data = self.removal_of_spaces(data)
        for index in range(len(new_data)):
            if index % 2 == 0:
                encrypted_text += new_data[index]
        for index in range(len(new_data)):
            if index % 2 == 1:        
                encrypted_text += new_data[index]  
        return encrypted_text

    def decryption(self,data: str):
        new_data = self.encryption(data)
        new_data = self.encryption(new_data)
        print(new_data)
        return new_data
        



