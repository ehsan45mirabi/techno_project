import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("لیست گوشی‌های موبایل")

url = "https://www.technolife.com/product/list/69_800_801/%D8%AA%D9%85%D8%A7%D9%85%DB%8C-%DA%AF%D9%88%D8%B4%DB%8C%E2%80%8C%D9%87%D8%A7"
base_url = "https://www.technolife.com"

if st.button("نمایش گوشی‌ها"):

    r = requests.get(url)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    names = soup.select("section.relative.w-full h2")
    prices = soup.select("div.flex.justify-end p")
    images = soup.select("div.relative.mx-auto a img")
    links = soup.select("div.relative.mx-auto a")

    for name, price, img, link in zip(names, prices, images, links):

        price_text = price.getText()

        if "." in price_text:
            continue

        price_number = price_text.replace("تومان", "").replace(",", "").strip()

        if not price_number.isdigit():
            continue

        price_number = int(price_number)

        if price_number < 3000000:
            continue

        col1, col2 = st.columns([1, 3])

        with col1:
            st.image(base_url + img.get("src"))

        with col2:
            st.write("📱", name.getText())
            st.write("💰 قیمت:", price_text)

            st.markdown(
                f"[💬 مشاهده نظرات کاربران]({base_url + link.get('href')})"
            )

            st.markdown(
                f"[🛒 خرید محصول]({base_url + link.get('href')})"
            )

        st.write("---")