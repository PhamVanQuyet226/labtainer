
import numpy as np
from PIL import Image

def text_to_bits(text):
    return ''.join(format(ord(c), '08b') for c in text)

def encode(img_path, message, out_path):
    img = Image.open(img_path).convert("L")
    data = np.array(img)

    bits = text_to_bits(message)

    h, w = data.shape
    idx = 0

    for i in range(0, h, 2):
        for j in range(0, w, 2):
            if idx >= len(bits):
                break

            block = data[i:i+2, j:j+2]
            if block.shape != (2,2):
                continue

            bit = int(bits[idx])
            total = int(block.sum())

            if (total % 2) != bit:
                block[0][0] = (block[0][0] + 1) % 256

            data[i:i+2, j:j+2] = block
            idx += 1

    Image.fromarray(data).save(out_path)
    print("done")

if __name__ == "__main__":
    encode("input_image.png","HELLO","stego.png")
