"""Small bitmap alphabet shared by the desk and the section labels."""

from itertools import groupby

GLYPHS = dict(
    zip(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789&.-/>: ",
        [
            "0e11111f111111",
            "1e11111e11111e",
            "0f10101010100f",
            "1e11111111111e",
            "1f10101e10101f",
            "1f10101e101010",
            "0f10101711110f",
            "1111111f111111",
            "1f04040404041f",
            "0702020212120c",
            "11121418141211",
            "1010101010101f",
            "111b1515111111",
            "11191513111111",
            "0e11111111110e",
            "1e11111e101010",
            "0e11111115120d",
            "1e11111e141211",
            "0f10100e01011e",
            "1f040404040404",
            "1111111111110e",
            "11111111110a04",
            "1111111515150a",
            "11110a040a1111",
            "11110a04040404",
            "1f01020408101f",
            "0e11131519110e",
            "040c040404040e",
            "0e11010204081f",
            "1e01010e01011e",
            "02060a121f0202",
            "1f10101e01011e",
            "0e10101e11110e",
            "1f010204080808",
            "0e11110e11110e",
            "0e11110f01010e",
            "0c12140815120d",
            "00000000000606",
            "0000001f000000",
            "01010204081010",
            "10080402040810",
            "00040000000400",
            "00000000000000",
        ],
    )
)


def label(word, x, y, colour, scale: float = 1):
    lines = []
    for i, c in enumerate(word.upper()):
        for j, row in enumerate(bytes.fromhex(GLYPHS[c])):
            pos = i * 6
            for bit, run in groupby(f"{row:05b}"):
                width = len(list(run))
                if bit == "1":
                    lines.append(f"M{pos} {j}h{width}v1h-{width}z")
                pos += width
    return f'<path fill="{colour}" transform="translate({x} {y}) scale({scale})" d="{"".join(lines)}"/>'
