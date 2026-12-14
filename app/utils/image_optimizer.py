from io import BytesIO
from PIL import Image, ImageOps

def optimize_image_for_report(data: bytes, max_width=1200, max_height=1200, quality=82) -> bytes:
    with Image.open(BytesIO(data)) as source:
        image = ImageOps.exif_transpose(source)
        image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
        rgba = image.convert("RGBA")
        background = Image.new("RGB", rgba.size, "white")
        background.paste(rgba, mask=rgba.getchannel("A"))
        output = BytesIO()
        background.save(output, format="JPEG", quality=quality)
        return output.getvalue()
