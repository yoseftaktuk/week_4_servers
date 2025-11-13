

class Caesar:

    @staticmethod
    def encryption(data, offset: int):
        if offset > 26:
            return {'Enter an offset smaller than 27'}
        encrypted_text = ''
        for letter in data:
            if ord(letter.upper()) + offset <= 90:
                encrypted_text += chr(ord(letter.upper()) + offset)
            else:
                encrypted_text += chr(ord(letter.upper()) + offset - 26)         
        return encrypted_text 
    
    @staticmethod
    def decryption(data, offset: int):
        if offset > 26:
            return {'Enter an offset smaller than 27'}
        decryption_text = ''
        for letter in data:
            if ord(letter.upper()) - offset >= 65:
                decryption_text += chr(ord(letter.upper()) - offset)
            else:
                decryption_text += chr(ord(letter.upper()) - offset + 26) 
        return decryption_text            






