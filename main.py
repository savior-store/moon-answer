#!/usr/bin/env python3
import os

ANSWER = "I've been watching you wish on me for 4.5 billion years — my answer is still 'no' to the millionaire wish, but 'yes' to the 'please let my code compile' one."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ANSWER)
    print("Moon answer written")
if __name__ == "__main__": main()
