
import numpy as np
from PIL import Image

def bits_to_text(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c,2)) for c in chars if len(c)==8)

img = Image.open("input_image.png").convert("L")
data = np.array(img)

bits = ""

for i in range(0, data.shape[0], 2):
    for j in range(0, data.shape[1], 2):
        block = data[i:i+2, j:j+2]
        if block.shape != (2,2):
            continue
        bits += str(int(block.sum()%2))

print(bits_to_text(bits))
