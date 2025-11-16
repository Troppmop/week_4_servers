from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
import uvicorn

from models.message import CaeserMSG, Message

alphabet_index = ord('z') - ord('a')

def process(message):
    new_message = ""
    for letter in message.text:
        match message.mode:
            case 'encrypt':
                coded_letter = (ord(letter) + message.offset) % alphabet_index
                encrypted_letter = chr(coded_letter)
                print(encrypted_letter)
            case 'decrypt':
                coded_letter = (ord(letter) - message.offset) % alphabet_index
                encrypted_letter = chr(coded_letter)
                
        new_message += encrypted_letter
    return new_message

def encrypt(message:Message):
    msg = message.text
    first = ""
    second = ""
    for i in range(len(msg)):
        if i % 2 == 0:
            first += msg[i]
        else:
            second += msg[i]
    msg = first + second
    return msg

def decrypt(message:Message):
    msg = message.text
    new_msg = ""
    msg_len = len(msg)
    first = msg[0:msg_len/2]
    second = msg[msg_len/2:-1]
    for i in range(len(first)):
        if i % 2 == 0:
            new_msg+=first[i]
        else:
            new_msg += second[i]
    
    return new_msg

app = FastAPI()

#test routes
@app.get('/test')
def test_response():
    return {"msg":"hi from test"}

@app.get('/test/{name}')
def add_user(name:str):
    with open('names.txt', 'a') as names:
        names.write(name)
        names.write('\n')
    print(f"added {name} to names.txt")
    return {"msg":"saved user"}

#caeser routes
@app.post('/caeser')
def process_message(message:CaeserMSG):
    response = {}
    match message.mode:
        case 'encrypt':
            response.update({'encrypt':process(message)})
        case 'decrypt':
            response.update({'decrypt':process(message)})    
    print(response)
    return response


#fence routes
@app.get('/fence/encrypt')
def fence_encryption(text:Message):
    response = {"encrypted_text":""}
    response['encrypted_text'] = encrypt(text.text)
    return response

@app.post('/fence/decrypt')
def fence_decryption(message:Message):
    response = {"decrypted":""}
    response['decrypted'] = decrypt(message.text)
    return response

if __name__ == "__main__":
    uvicorn.run(app, host='localhost', port=8000)