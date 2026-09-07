import scratchattach as sa
import requests
from PIL import Image
import io

session = 
cloud = session.connect_cloud("OUR_PROJECT")
client = cloud.requests()

@client.request
def ping():
    return "HEYYYYYYYYYYYY"

@client.request
def getPfp(argument1, argument2):
    try:
        qual = int(argument2)
        user = sa.get_user(argument1)
        url = user.icon_url
        response = requests.get(url)
        img_bytes = io.BytesIO(response.content)

        img = Image.open(img_bytes).convert("RGB")
        img = img.resize((qual, qual), Image.LANCZOS)

        pixels = []

        for y in range(qual):
            for x in range(qual):
                r, g, b = img.getpixel((x, y))
                pixels.append(f"{r:02X}{g:02X}{b:02X}")

        print("".join(pixels))
        return "".join(pixels)
        
    except Exception as e:
        print(str(e))
        return str(e)
    
@client.event
def on_ready():
    print("Request Handler is running")

client.start()
