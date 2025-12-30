import os
import struct
import shutil

file_features = {
    'JPG': b'\xff\xd8\xff',
    'PNG': b'\x89PNG\r\n\x1a\n',
    'BMP': b'BM',
    'PDF': b'%PDF',
    'DOCX': b'PK\x03\x04',
    'PPTX': b'PK\x03\x04',
    'EXE': b'MZ'
}

def check_file_type(file_path):
    with open(file_path, 'rb') as file:
        header = file.read(8)
        for ext, signature in file_features.items():
            if header.startswith(signature):
                return ext
        return '-1'


if __name__ == "__main__":

    normal = 'CatchMeIfYouCan/正常'
    abnormal = 'CatchMeIfYouCan/异常'

                 
    if not os.path.exists(normal):
        os.makedirs(normal)
                
    if not os.path.exists(abnormal):
        os.makedirs(abnormal)

    for root,_,files in os.walk('CatchMeIfYouCan'):
        for file in files:
            file_path = os.path.join(root,file)
            file_suff = os.path.splitext(file)[1][1:].upper()
            actual_suff = check_file_type(file_path)
            if actual_suff != '-1' and file_suff == actual_suff:
                tar_dir = os.path.join(normal,file_suff)
            else:
                tar_dir = abnormal
            if not os.path.exists(tar_dir):
                os.makedirs(tar_dir)
            shutil.move(file_path,os.path.join(tar_dir,file))         
       
            


            
        


                
