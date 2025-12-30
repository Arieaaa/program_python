
base = [chr(i) for i in range(ord('A'),ord('A')+26)]

base +=[chr(i) for i in range(ord('a'),ord('a')+26)]

base +=[i for i in range(0,10)]

base +=['+','/']

text='Man'

temp=[]

base64Encrypt=''

for char in text:
    number = ord(char)
    string = bin(number)
    temp1=list(string[2:])
    while(len(temp1)<8):
        temp1.insert(0,'0')
    temp+=temp1

while(len(temp)%6!=0):
    temp.append('0')

while(temp!=[]):
    string = ''.join(map(str,temp[:6]))
    number = int(string,base=2)
    del temp[:6]
    base64Encrypt += base[number]


print(base64Encrypt)

