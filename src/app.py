import streamlit as st
import requests
from bs4 import BeautifulSoup
st.title('فروسگاه تکنولایف')

url = 'https://www.technolife.com/product/list/69_800_801/%D8%AA%D9%85%D8%A7%D9%85%DB%8C-%DA%AF%D9%88%D8%B4%DB%8C%E2%80%8C%D9%87%D8%A7'

if st.button('نمایش کالا'):
     with st.spinner("در حال دریافت اطلاعات از Technolife ..."):
        response = requests.get(url)
html_text = response.text
soup = BeautifulSoup(html_text, 'html.parser')
print(soup)
items = soup.select('section.relative.w-full')
descriptions = soup.select('section.relative.w-full h2')
prices = soup.select('div.flex.justify-end p')