from PIL import Image

# ── Configuration (Edit these) ─────────────────────────────────────────────────
INPUT_PATH   = "input.jpg"
OUTPUT_PATH  = "output.jpg"

TARGET_WIDTH  = 1392       # Set to None to ignore
TARGET_HEIGHT = 768      # Set to None to ignore
SCALE_FACTOR  = None     # e.g. 0.5 = 50%, 2.0 = 200%. Overrides width/height if set
KEEP_ASPECT   = True     # True = no distortion, False = force exact size
# ───────────────────────────────────────────────────────────────────────────────

def resize_image(input_path, output_path, width=None, height=None, scale=None, keep_aspect=True):
    img = Image.open("D:\\RUPP UNIVERSITY\\YEAR2\\term 2\\Web\\Bootstrap\\Anh-Blog-VVJ-2.jpg")
    original_width, original_height = img.size
    print(f"Original size: {original_width} x {original_height}")

    if scale:
        new_width  = int(original_width  * scale)
        new_height = int(original_height * scale)

    elif width and height:
        if keep_aspect:
            ratio      = min(width / original_width, height / original_height)
            new_width  = int(original_width  * ratio)
            new_height = int(original_height * ratio)
        else:
            new_width, new_height = width, height

    elif width:
        new_width  = width
        new_height = int(original_height * (width / original_width)) if keep_aspect else original_height

    elif height:
        new_height = height
        new_width  = int(original_width * (height / original_height)) if keep_aspect else original_width

    else:
        raise ValueError("Provide at least one of: width, height, or scale.")

    resized = img.resize((new_width, new_height), Image.LANCZOS)
    resized.save(output_path)
    print(f"Resized to : {new_width} x {new_height}")
    print(f"Saved at   : {output_path}")


resize_image(INPUT_PATH, OUTPUT_PATH, width=TARGET_WIDTH, height=TARGET_HEIGHT, scale=SCALE_FACTOR, keep_aspect=KEEP_ASPECT)