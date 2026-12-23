
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = [
    {"Ho_ten": "Nguyễn Văn An", "Chuyen_can": 9.0, "Giua_ky": 8.5, "Cuoi_ky": 9.0},
    {"Ho_ten": "Trần Thị Hoà", "Chuyen_can": 8.0, "Giua_ky": 8.6, "Cuoi_ky": 7.5},
    {"Ho_ten": "Huỳnh Gia Hân", "Chuyen_can": 7.5, "Giua_ky": 7.0, "Cuoi_ky": 8.0},
    {"Ho_ten": "Huỳnh Gia Bảo", "Chuyen_can": 6.0, "Giua_ky": 5.0, "Cuoi_ky": 4.5},
    {"Ho_ten": "Trần Thị Kim Thanh", "Chuyen_can": 9.0, "Giua_ky": 8.0, "Cuoi_ky": 7.6},
    {"Ho_ten": "Trần Thành Đạt", "Chuyen_can": 7.0, "Giua_ky": 7.2, "Cuoi_ky": 8.4},
    {"Ho_ten": "Ngô Gia Huy", "Chuyen_can": 9.5, "Giua_ky": 9.0, "Cuoi_ky": 8.0},
    {"Ho_ten": "Nguyễn Nhật Nam", "Chuyen_can": 8.0, "Giua_ky": 8.5, "Cuoi_ky": 7.5},
    {"Ho_ten": "Nguyễn Ngọc Nhi", "Chuyen_can": 8.0, "Giua_ky": 8.6, "Cuoi_ky": 6.8},
    {"Ho_ten": "Trần Anh Khoa", "Chuyen_can": 7.5, "Giua_ky": 6.0, "Cuoi_ky": 7.5},
]
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại",
    }),
    use_container_width=True,
    hide_index=True,
)

st.subheader("Thống kê lớp")
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
c4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

st.subheader("Tra cứu sinh viên")
chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == chon].iloc[0]
s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", sv["Chuyen_can"])
s2.metric("Giữa kỳ", sv["Giua_ky"])
s3.metric("Cuối kỳ", sv["Cuoi_ky"])
s4.metric("Tổng kết", sv["Tong_ket"])
s5.metric("Xếp loại", sv["Xep_loai"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh(df["Ho_ten"][::-1], df["Tong_ket"][::-1], color="cornflowerblue")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.6)
st.pyplot(fig)

st.markdown("---")
st.markdown(
    "<p style='font-size:12px;color:gray;text-align:center;'>Tô Thị Kim Ngọc - MSSV: <b>NHẬP_MSSV</b></p>",
    unsafe_allow_html=True,
)
