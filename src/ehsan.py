import streamlit as st
import requests
from bs4 import BeautifulSoup

# ---------- تنظیمات صفحه ----------
st.set_page_config(
    page_title="Technolife Mobile Shop",
    layout="wide"
)

st.title("📱 فروشگاه موبایل (Technolife)")
st.write("نمایش گوشی‌ها + فیلتر قیمت + مشاهده نظرات + هدایت به خرید")

# ---------- آدرس سایت ----------
URL = "https://www.technolife.com/product/list/69_800_801/%D8%AA%D9%85%D8%A7%D9%85%DB%8C-%DA%AF%D9%88%D8%B4%DB%8C%E2%80%8C%D9%87%D8%A7"
BASE_URL = "https://www.technolife.com"


# ---------- تابع تبدیل قیمت ----------
def parse_price(price_text):
    price_text = price_text.replace("تومان", "").replace(",", "").strip()
    if price_text.isdigit():
        return int(price_text)
    return None


# ---------- دکمه دریافت اطلاعات ----------
if st.button("🔄 دریافت و به‌روزرسانی لیست گوشی‌ها"):

    with st.spinner("در حال دریافت اطلاعات از Technolife ..."):
        response = requests.get(URL)

    if response.status_code != 200:
        st.error("❌ خطا در دریافت اطلاعات")
        st.stop()

    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    descriptions = soup.select("section.relative.w-full h2")
    prices = soup.select("div.flex.justify-end p")
    images = soup.select("div.relative.mx-auto a img")
    links = soup.select("div.relative.mx-auto a")

    products = []

    for desc, price, img, link in zip(descriptions, prices, images, links):

        price_text = price.getText()

        # حذف قیمت‌های نامعتبر
        if "." in price_text:
            continue

        price_value = parse_price(price_text)
        if price_value is None:
            continue

        # فیلتر قیمت‌های غیرمنطقی
        if price_value < 3_000_000 or price_value > 150_000_000:
            continue

        products.append({
            "name": desc.getText(),
            "price_text": price_text,
            "price_value": price_value,
            "image": BASE_URL + img.get("src"),
            "link": BASE_URL + link.get("href")
        })

    if not products:
        st.warning("محصولی برای نمایش وجود ندارد")
        st.stop()

    # ---------- فیلتر قیمت ----------
    min_price = min(p["price_value"] for p in products)
    max_price = max(p["price_value"] for p in products)

    st.sidebar.header("🔍 فیلتر قیمت")
    selected_price = st.sidebar.slider(
        "بازه قیمت (تومان)",
        min_price,
        max_price,
        (min_price, max_price),
        step=500_000
    )

    st.success(f"✅ {len(products)} محصول دریافت شد")

    # ---------- نمایش محصولات ----------
    for p in products:

        if not (selected_price[0] <= p["price_value"] <= selected_price[1]):
            continue

        col1, col2 = st.columns([1, 3])

        with col1:
            st.image(p["image"], use_container_width=True)

        with col2:
            st.subheader(p["name"])
            st.write(f"💰 **قیمت:** {p['price_text']}")

            # مشاهده نظرات
            with st.expander("💬 مشاهده نظرات کاربران"):
                st.markdown(
                    f"[مشاهده نظرات در سایت Technolife]({p['link']}#comments)",
                    unsafe_allow_html=True
                )
                st.info(
                    "نظرات کاربران به‌صورت داینامیک در سایت اصلی بارگذاری می‌شوند."
                )

            # دکمه خرید
            st.markdown(
                f"""
                <a href="{p['link']}" target="_blank">
                    <button style="
                        background-color:#ff4b4b;
                        color:white;
                        padding:10px 22px;
                        border:none;
                        border-radius:8px;
                        cursor:pointer;
                        font-size:15px;
                        margin-top:10px;">
                        🛒 خرید و ورود به درگاه پرداخت
                    </button>
                </a>
                """,
                unsafe_allow_html=True
            )

        st.divider()