import sys
from PIL import Image
from PIL.ExifTags import TAGS
from datetime import datetime

def get_exif_data(image_path):
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        if not exif_data:
            print("No EXIF data found.")
            return

        tags = {TAGS.get(tag, tag): value for tag, value in exif_data.items()}

        make = tags.get('Make', 'N/A')
        model = tags.get('Model', 'N/A')
        focal_length = tags.get('FocalLength', 'N/A')
        fnumber = tags.get('FNumber', 'N/A')
        exposure_time = tags.get('ExposureTime', 'N/A')
        iso = tags.get('ISOSpeedRatings', 'N/A')
        datetime_original = tags.get('DateTimeOriginal', tags.get('DateTime', 'N/A'))

        # 格式化函数
        def format_fraction(value):
            if isinstance(value, tuple):
                return f"{value[0]/value[1]:.1f}" if value[1] != 0 else "N/A"
            return str(value)

        def format_exposure(value):
            try:
                if isinstance(value, tuple) and value[1] != 0:
                    return f"{value[0]}/{value[1]}s"
                val = float(value)
                if val != 0:
                    reciprocal = round(1 / val)
                    return f"1/{reciprocal}s"
                return "N/A"
            except Exception:
                return str(value)

        def format_datetime(dt_str):
            try:
                dt = datetime.strptime(dt_str, "%Y:%m:%d %H:%M:%S")
                return dt.strftime("%Y-%m-%d %H:%M")  # 去掉秒
            except:
                return dt_str  # 格式不符则原样返回

        # 输出结果
        print(f"Camera: {make} {model}")
        print(f"Focal Length: {format_fraction(focal_length)}mm")
        print(f"Aperture: f/{format_fraction(fnumber)}")
        print(f"Exposure Time: {format_exposure(exposure_time)}")
        print(f"ISO: {iso}")
        print(f"Date Taken: {format_datetime(datetime_original)}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("请将照片文件拖到本程序上运行。")
    else:
        get_exif_data(sys.argv[1])
    input("\n按任意键退出...")
