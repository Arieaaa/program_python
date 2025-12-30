from pathlib import Path
import jieba.analyse
import wordcloud
from wordcloud import STOPWORDS
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

movie_list = Path('./movies').glob('*.txt')

keywords = []
result = {}

for movie in movie_list:
    with open(movie,'r',encoding='utf8') as f:
        content = f.read()
        content = content.replace('©豆瓣','')
        content = content.replace(' ','')
        content = content.replace('  ','')
        content = content.replace('\n','')

        keywords += jieba.analyse.extract_tags(content,withWeight=True)

for key,value in keywords:
    if key not in result:
        result[key] = value
    else:
        result[key] += value    
        
result = dict(sorted(result.items(),key=lambda result:result[1],reverse=True))        

font_path = r'C:\Windows\Fonts\simfang.ttf'

ws = wordcloud.WordCloud(font_path=font_path,
                         width=2048,
                         height=1080,
                         background_color='white',
                         max_words=280,
                         contour_color='black',
                         contour_width=1)

#利用从外部导入的图片生成词云形状，更加美观
mask_image = np.array(Image.open('model.png'))

ws.mask = mask_image

ws.generate_from_frequencies(result)

ws.to_file('cloud.jpg')

plt.imshow(ws,interpolation='bilinear')
plt.axis("off")
plt.show()