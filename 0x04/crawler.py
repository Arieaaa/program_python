import requests
from bs4 import BeautifulSoup

import time
import os
import shutil

offset = 0
__path__='E:\wuyichen\0x05'
while True:
    print(f'请求第{offset+1}到第{offset+20+1}部电影信息...')
    url = f'https://movie.douban.com/j/chart/top_list?type=11&interval_id=100%3A90&action=&start={offset+20}&limit=20'

    HEADER = {
        'User-Agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0'
    }

    r = requests.get(url,headers=HEADER)
    movie_lists = r.json()

    if len(movie_lists) == 0:
        break

    for movie in movie_lists:
        title = movie['title']
        url = movie['url']

        r = requests.get(url,headers=HEADER)
        soup = BeautifulSoup(r.text,'html.parser')

        print(f'正在处理电影{title},URL是{url}...')

        html_element_list = soup.select('#link-report-intra > span.all.hidden')
        if len(html_element_list) == 0:
            html_element_list = soup.select('#link-report-intra')

        e = html_element_list[0]

        with open(title+'.txt','w',encoding='utf8') as f :
            f.write(e.get_text())
        
        #创建movies文件夹，并将写好的文件转移至movies文件夹中
        if not os.path.exists('movies'):
            os.mkdir('movies')

        shutil.move(f,'movies')    
        
    offset += 20
    time.sleep(3)            