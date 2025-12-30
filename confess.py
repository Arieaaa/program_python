def layer_1_rot13(message):
    # 完成此处的代码

    temp =''

    for char in message:
        number = ord(char)
        if(ord('a')<=number<=ord('z')):
            number += 13
            if(number>ord('z')):
                number -= 26
        if(ord('A')<=number<=ord('Z')):
            number +=13
            if(number>ord('Z')):
                number -= 26
        temp += chr(number)        

    return temp

    pass


def layer_2_ascii_encode(message):
    # 完成此处的代码

    temp = ''

    for char in message:
    
        number = ord(char)
    
        hex_string = hex(number)
    
        temp += hex_string[2:]

    return temp

    pass


def layer_2_ascii_decode(message):
    # 完成此处的代码

    temp=''

    string=''

    for char in message:
        temp+=char

        if(len(temp)==1):
            continue

        if(len(temp)==2):
            temp = '0x'+temp
            n=int(temp,base=16)
            letter=chr(n)
            string+=letter
            temp=''
            continue
    return string 

    pass


def encode(message):
    encoded_message = layer_1_rot13(message)
    encoded_message = layer_2_ascii_encode(encoded_message)

    return encoded_message


def decode(encoded_message):
    decoded_message = layer_2_ascii_decode(encoded_message)
    decoded_message = layer_1_rot13(decoded_message)

    return decoded_message


if __name__ == '__main__':
    message = 'I Love Python.'

    encoded = encode(message)
    print(encoded)

    decoded = decode(encoded)
    print(decoded)
