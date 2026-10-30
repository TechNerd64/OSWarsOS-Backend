
import requests
from PIL import Image
import io
import scratchattach as sa

def getPfp(username, quality):
    try:
        qual = int(quality)

        user = sa.get_user(username)
        url = user.icon_url

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        img_bytes = io.BytesIO(response.content)

        img = Image.open(img_bytes).convert("RGB")
        img = img.resize((qual, qual), Image.Resampling.LANCZOS)

        pixels = []

        for y in range(qual):
            for x in range(qual):
                r, g, b = img.getpixel((x, y))
                pixels.append(f"{r:02X}{g:02X}{b:02X}")

        print(f"Successfully fetched pfp for {username} with quality {qual}")

        return "".join(pixels)

    except Exception as e:
        return str(e)

