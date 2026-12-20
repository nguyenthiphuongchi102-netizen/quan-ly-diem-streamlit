import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Nguyễn Thị Phương Chi",
        "Lê Minh Dũng",
        "Phạm Thu Hà",
        "Hoàng Thị Lan",
        "Đỗ Quang Minh",
        "Vũ Hải Nam",
        "Bùi Hoàng Phúc",
        "Đặng Thùy Trang",
    ],
    "Chuyen_can": [8.0, 9.0, 9.5, 9.5, 8.0, 7.0, 9.0, 6.0, 8.5, 9.5],
    "Giua_ky": [7.5, 8.0, 8.5, 9.0, 7.0, 5.0, 8.0, 4.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.2, 8.8, 9.2, 6.8, 4.8, 8.6, 4.2, 7.2, 9.4],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Tong_ket']:.2f}", sv_max["Ho_ten"])
c3.metric("Thấp nhất", f"{sv_min['Tong_ket']:.2f}", sv_min["Ho_ten"])
c4.metric("Số SV đạt", f"{so_dat}/10")

st.subheader("Tra cứu sinh viên")
chon_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == chon_sv].iloc[0]
st.write(
    f"Chuyên cần: **{sv['Chuyen_can']}** | Giữa kỳ: **{sv['Giua_ky']}** | "
    f"Cuối kỳ: **{sv['Cuoi_ky']}** | Tổng kết: **{sv['Tong_ket']:.2f}** | "
    f"Xếp loại: **{sv['Xep_loai']}**"
)

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ten_ngan = [ten.split()[-1] for ten in df["Ho_ten"]]
bars = ax.bar(ten_ngan, df["Tong_ket"], color="#4A90E2")
ax.set_title("Điểm tổng kết 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10.5)
for bar, diem in zip(bars, df["Tong_ket"]):
    ax.text(bar.get_x() + bar.get_width() / 2, diem + 0.15, f"{diem:.2f}", ha="center")
st.pyplot(fig)

st.markdown(
    "<p style='font-size:12px; color:gray;'>Người tạo: Nguyễn Thị Phương Chi - MSSV: 045308006099 - Lớp: AI79</p>",
    unsafe_allow_html=True,
)
