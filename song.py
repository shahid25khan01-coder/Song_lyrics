import sys
import time

def print_lyrics():
    lyrics = [
        "Dil ki baat main kaise kahoon,",
        "Chup sa rehta hoon main har pal.",
        "Sapno mein aaye teri woh tasveer,",
        "uskura doon main khud se hi halke halke.",
        "Teri yaadon ka sahara lekar,",
        "aj bhi chalta hoon main akela.",
        "Khwaab tere jo dhadkan bane,",
        "Unko chhodun main kaise bhala.",
        "Tu mil jaaye bas ek baar,",
        "Rang bhar jaaye saara jag saara.",
        "Mere dil ki har ek dhadkan,",
        "Tujhko hi pukare baar-baar",
    ]

    delays = [
        0.8, 0.8
    ]

    print("@shahid_khan025\n")
    print("I am Done ❤️:\n")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)   # print without newline
            sys.stdout.flush()       # force output to appear
            time.sleep(0.06)         # typing effect
        print()                       # newline after each line

        if i < len(delays):           # delay before next line
            time.sleep(delays[i])

if __name__ == "__main__":
    print_lyrics()
