from PIL import Image
from pillow_heif import register_heif_opener
from pathlib import Path

register_heif_opener()

def convert_heic(input_path, output_path, output_format):
    try:
        img = Image.open(input_path)
        img = img.convert("RGB")
        img.save(output_path, output_format, quality=95)
        print("saving the final image")
    
    except Exception as e:
        print(f"Error converting {input_path} to {output_path}: {e}")

# def convert_to_png(input_path, output_path):
#     try:
#         img = Image.open(input_path)
#         img = img.convert("RGB")
#         img.save(output_path, "PNG", quality=95)
#         print("saving the final image")

#     except Exception as e:
#         print(f"Error converting {input_path} to {output_path}: {e}")

def main():
    input_path1 = Path("./Converter/image1.heic")
    output_path1 = Path("./Converted_jpeg.jpeg")
    input_path2 = Path("./Converter/image2.heic")
    output_path2 = Path("./Converted_png.png")

    if not input_path1.exists():
        print(f"Input file not found at: {input_path1.resolve()}")
        return
    if not input_path2.exists():
        print(f"Input file not found at: {input_path2.resolve()}")
        return    
    convert_heic(input_path=input_path1, output_path=output_path1, output_format="JPEG")
    convert_heic(input_path=input_path2, output_path=output_path2, output_format="PNG")
    
    
if __name__ == "__main__":
    main()
