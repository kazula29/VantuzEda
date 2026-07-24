import streamlit as st
from PIL import Image
st.title("ВантузЕда.ru")
st.header("У нас целых три новинки!")
col1, col2, col3 = st.columns(3)
with col1:
    img = Image.open("images (1).jpg")
    st.image(img, width=200)

with col2:
    img = Image.open("images (2).jpg")
    st.image(img, width=200)

with col3:
    img = Image.open("images.jpg")
    st.image(img, width=200)

st.subheader("Пицца пипетка   Бургер губка  Суши катушка")

hobby = st.selectbox("Что закажите?", ['Выбрать', 'Пицца пипетка', 'Бургер губка', 'Суши катушка'])

if st.button("Сделать заказ"):
    st.text("Положи мамину карточку на место и больше так не делай!!!")