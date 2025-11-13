from fastapi import FastAPI
import uvicorn
from Caesar_cipher import caesar_cipher
from Fence_encryption import fence_enctyption
from fileEndler import file_endler
file_endler_ = file_endler.FileEndler()
caesar_cipher_ = caesar_cipher.Caesar()
fence_enctyption_ = fence_enctyption.Fence()


app = FastAPI()


@app.get('/test')
def test():
    return { 'msg': 'hi from test'} 

@app.get('/test/:{name}')
def return_name(name: str):
    file_endler_.seve_data(name)
    return { 'msg': 'saved user'} 


@app.post('/caesar')
def add_name(text: str, oofst: int, mode: str):
    body = {'text': text, 'oofset': oofst, 'mode': mode}
    if body['mode'] == "encrypt":
        encrypted_text = caesar_cipher_.encryption(body['text'], oofst)
        return {"encrypted_text": encrypted_text}
    elif body['mode'] == 'decrypt':
        decrypted_text = caesar_cipher_.decryption(body['text'], oofst)
        return {'decrypted_text': decrypted_text}


@app.get('/fence/encrypt')
def text_encryption(text: str):
    text = {'text': text}
    encrypted_text = fence_enctyption_.encryption(text['text'])
    return { "encrypted_text": encrypted_text } 

@app.post('/fence/decrypt/{text}')
def text_encryption_url(text: str):
    body = {'text':text}
    decrypted_text = fence_enctyption_.decryption(body['text'])
    return decrypted_text


if __name__ == '__main__':
    uvicorn.run(app, host='localhost', port=8000)