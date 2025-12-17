import streamlit as st
import pandas as pd
import numpy as np

st.title("Xin chào Streamlit!")
st.write("Đây là ứng dụng đầy tiên của tôi sử dụng Streamlit.")

# CỘT BÊN TRÁI
st.sidebar.header("Công cụ điều khiển")
# Tạo một ô nhập liệu
ten = st.sidebar.text_input("Bạn tên là gì?")

# Hiển thị lời chào nếu người dùng đã nhập tên
if ten:
    st.write(f"Chào bạn {ten}, chúc bạn học vui vẻ!")

# Tạo thanh trượt để chọn tuổi
tuoi = st.sidebar.slider("Chọn độ tuổi của ban:", 0, 100, 26)

st.write(f"Bạn đang {tuoi} tuổi.")

# Khu vực hiển thị dữ liệu
st.header("Khu vực hiển thị dữ liệu")
# Tạo một bảng dữ liệu ngẫu nhiên (10 hàng, 2 cột)
df = pd.DataFrame(
    np.random.randn(10,2),
    columns=["Cột A", "Cột B"]
)

# Tạo 2 cột: col 1 (bên trái) và col 2 (bên phải)
col1, col2 = st.columns(2)

with col1:
    st.write("Bảng dữ liệu:")
    st.write(df)

with col2:
    st.write("Biểu đồ dữ liệu:")
    # Tạo hộp chọn:
    chon_cot = st.selectbox(
        "Bạn muốn xem dữ liệu nào?",
        ("Cột A", "Cột B")
    )
    st.line_chart(df[chon_cot])

st.header("Bản đồ (Map)")
# Tạo dữ liệu giả lập tại thành phố Hồ Chí Minh
map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [10.7769, 106.7009],
    columns=['lat', 'lon']
)

st.map(map_data)

st.sidebar.write("---")

if st.sidebar.button("Hoàn thành bài học"):
    st.balloons()
    st.write("Chúc mừng bạn đã hoàn thành bài học! 🎉")