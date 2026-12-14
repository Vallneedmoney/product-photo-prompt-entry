import os

ENTRY = """FORMULA — swap only [product]:
Studio photo of [product], [angle: 45° three-quarter, eye-level], [lens: 85mm f/8, sharp front-to-back], [light: 60×60cm softbox 45° left, 5600K, white bounce right, soft contact shadow], [background: seamless #F2F2F2, no horizon], [style: photorealistic e-commerce hero, true colour, centred, square crop, 15% margin], no hands/text/watermark/distortion/extra props.
EXAMPLE:
Studio photo of matte sage ceramic mug, 45° three-quarter, eye-level, 85mm f/8, sharp front-to-back, 60×60cm softbox 45° left, 5600K, white bounce right, soft contact shadow, seamless #F2F2F2 background, no horizon, photorealistic e-commerce hero, true colour, centred, square crop, 15% margin, no hands/text/watermark/distortion/extra props."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
