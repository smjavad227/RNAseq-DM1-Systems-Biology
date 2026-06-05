import os
import sys

def list_all_files(startpath, output_file="full_project_structure.txt"):
    with open(output_file, 'w', encoding='utf-8') as f:
        for root, dirs, files in os.walk(startpath):
            # محاسبه سطح تو رفتگی
            level = root.replace(startpath, '').count(os.sep)
            indent = '│   ' * level
            f.write(f'{indent}├── {os.path.basename(root)}\n')
            subindent = '│   ' * (level + 1)
            for file in files:
                f.write(f'{subindent}├── {file}\n')
    print(f"ساختار کامل پروژه در فایل {output_file} ذخیره شد.")

if __name__ == "__main__":
    # مسیر ریشه پروژه را مشخص کن (همان جایی که اسکریپت اجرا می‌شود)
    project_root = r"E:\RNAseq_DM1_Project"
    if not os.path.exists(project_root):
        print("مسیر پروژه پیدا نشد. لطفاً مسیر صحیح را وارد کنید.")
        sys.exit(1)
    list_all_files(project_root)
    print("حالا فایل full_project_structure.txt را باز کن و محتوای آن را برای من کپی کن.")