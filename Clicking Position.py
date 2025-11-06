import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import openpyxl

def open_image():
    global img_tk, img_label, img_dpi
    file_path = filedialog.askopenfilename()
    if file_path:
        img = Image.open(file_path)
        img_tk = ImageTk.PhotoImage(img)
        img_label.config(image=img_tk)
        img_label.image = img_tk
        coords_listbox.delete(0, tk.END)
        # DPI 정보 추출
        dpi = img.info.get('dpi', (96, 96))[0]  # (가로dpi, 세로dpi)
        img_dpi = dpi
        dpi_label.config(text=f"이미지 DPI: {img_dpi}")
        unit_label.config(text="좌표 단위: cm")  # 강제로 cm로 표시

def pixel_to_cm(value, dpi):
    return round((value / dpi) * 2.54, 3)

def click_event(event):
    x, y = event.x, event.y
    x_cm = pixel_to_cm(x, img_dpi)
    y_cm = pixel_to_cm(y, img_dpi)
    coords_listbox.insert(tk.END, f"{x_cm}, {y_cm}")

def save_to_excel():
    coords = [coords_listbox.get(idx) for idx in range(coords_listbox.size())]
    if not coords:
        return
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "좌표값"
    ws.append(["X (cm)", "Y (cm)"])
    for coord in coords:
        x_cm, y_cm = coord.split(",")
        ws.append([float(x_cm.strip()), float(y_cm.strip())])
    file_path = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                             filetypes=[("Excel files", "*.xlsx")])
    if file_path:
        wb.save(file_path)

root = tk.Tk()
root.title("이미지 클릭 좌표(cm) 표시 및 엑셀 저장")

img_dpi = 96  # 디폴트 DPI

btn_load = tk.Button(root, text="이미지 불러오기", command=open_image)
btn_load.pack(pady=5)

unit_label = tk.Label(root, text="좌표 단위: cm")
unit_label.pack(pady=5)

dpi_label = tk.Label(root, text=f"이미지 DPI: {img_dpi}")
dpi_label.pack(pady=5)

img_label = tk.Label(root)
img_label.pack(side="left", padx=10, pady=10)
img_label.bind("<Button-1>", click_event)

coords_listbox = tk.Listbox(root, width=20, height=20)
coords_listbox.pack(side="right", padx=10, pady=10)

btn_save = tk.Button(root, text="좌표 엑셀 저장", command=save_to_excel)
btn_save.pack(pady=5)

info_label = tk.Label(root, text="이미지 클릭시 좌표(cm) 단위로 기록됩니다.")
info_label.pack(pady=5)

root.mainloop()