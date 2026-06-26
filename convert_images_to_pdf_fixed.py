import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

def convert_images_to_pdf():
    root = tk.Tk()
    root.withdraw()
    
    messagebox.showinfo("圖片轉 PDF 自動工具", "歡迎使用！接下來請選擇存放PDF的資料夾。")
    
    folder_path = filedialog.askdirectory(title="1. 請選擇圖片所在的資料夾")
    if not folder_path:
        return
        
    supported_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.webp', '.tiff')
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(supported_extensions)]
    
    if not files:
        messagebox.showerror("錯誤", "選取的資料夾內找不到任何支援的圖片檔案！\n請確認副檔名是否為 JPG 或 PNG。")
        return
        
    files.sort(key=natural_sort_key)
    
    pdf_path = filedialog.asksaveasfilename(
        title="2. 請選擇 PDF 儲存的位置與檔名",
        defaultextension=".pdf",
        filetypes=[("PDF 檔案", "*.pdf")],
        initialfile="題目合集_1_200.pdf"
    )
    
    if not pdf_path:
        return
        
    # 強制確保副檔名為 .pdf
    if not pdf_path.lower().endswith('.pdf'):
        pdf_path += '.pdf'
        
    images = []
    success_count = 0
    
    for file in files:
        img_path = os.path.join(folder_path, file)
        try:
            img = Image.open(img_path).convert('RGB')
            images.append(img)
            success_count += 1
        except Exception as e:
            print(f"無法讀取檔案 {file}: {e}")
            
    if images:
        try:
            # 加入 format="PDF" 強制指定儲存格式
            images[0].save(pdf_path, format="PDF", save_all=True, append_images=images[1:])
            messagebox.showinfo("轉換成功", f"太棒了！已成功將 {success_count} 張圖片依序合併為一個 PDF 檔案！\n儲存路徑：{pdf_path}")
        except Exception as e:
            messagebox.showerror("錯誤", f"儲存 PDF 時發生錯誤：\n{e}")
    else:
        messagebox.showerror("錯誤", "沒有成功讀取到任何圖片，請檢查檔案是否損壞。")

if __name__ == "__main__":
    convert_images_to_pdf()
