import requests
from bs4 import BeautifulSoup

url = 'https://www.technolife.com/product/list/69_800_801/%D8%AA%D9%85%D8%A7%D9%85%DB%8C-%DA%AF%D9%88%D8%B4%DB%8C%E2%80%8C%D9%87%D8%A7'

response = requests.get(url)
# print(response)
if response.status_code == 200:
    response.encoding = 'utf-8'
    html_text = response.text
    soup = BeautifulSoup(html_text, 'html.parser')
    # print(soup)
    # items = soup.select('section.relative.w-full')
    descriptions = soup.select('section.relative.w-full h2')
    prices = soup.select('div.flex.justify-end p')
    for desc in descriptions:
        print(desc.getText())
    print('-'*30)
    for price in prices:
        if '.' not in price.getText(): 
            print(price.getText())
    print('-'*30)
    images = soup.select('div.relative.mx-auto a img')
    base_image_url = 'https://www.technolife.com'
    for img in images:
        src=  base_image_url + img.get('src')
        file_name = src.split('/')[-1]
        with open(f'./images/{file_name}', 'wb') as f:
            r = requests.get(src)
            f.write(r.content)
        # print(img.get('src'))
        # print(img.get('title'))
    # f =  open('1.txt', 'r')
    # print(descriptions)
