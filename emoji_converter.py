#!/usr/bin/env python3
"""
🎨 Emoji Converter - Convert text to emojis and vice versa
"""

import re
import sys

# === Emoji Dictionary ===
WORD_TO_EMOJI = {
    # Emotions & Faces
    "happy": "😊", "sad": "😢", "angry": "😠", "love": "❤️",
    "laugh": "😂", "cry": "😭", "wink": "😉", "cool": "😎",
    "shocked": "😲", "confused": "😕", "tired": "😴", "sick": "🤒",
    "crazy": "🤪", "thinking": "🤔", "nervous": "😰", "excited": "🤩",
    "scared": "😱", "bored": "😒", "proud": "🥹", "fun": "🥳",

    # Nature
    "sun": "☀️", "moon": "🌙", "star": "⭐", "rain": "🌧️",
    "snow": "❄️", "fire": "🔥", "water": "💧", "tree": "🌳",
    "flower": "🌸", "rose": "🌹", "leaf": "🍃", "earth": "🌍",
    "mountain": "⛰️", "ocean": "🌊", "cloud": "☁️", "lightning": "⚡",
    "wind": "🌬️", "rainbow": "🌈", "night": "🌃", "desert": "🏜️",

    # Animals
    "cat": "🐱", "dog": "🐶", "bird": "🐦", "fish": "🐟",
    "lion": "🦁", "tiger": "🐯", "bear": "🐻", "rabbit": "🐰",
    "fox": "🦊", "wolf": "🐺", "monkey": "🐵", "elephant": "🐘",
    "snake": "🐍", "frog": "🐸", "horse": "🐴", "cow": "🐮",
    "pig": "🐷", "chicken": "🐔", "duck": "🦆", "penguin": "🐧",
    "owl": "🦉", "bee": "🐝", "butterfly": "🦋", "dragon": "🐉",

    # Food & Drink
    "pizza": "🍕", "burger": "🍔", "cake": "🎂", "coffee": "☕",
    "tea": "🍵", "beer": "🍺", "wine": "🍷", "apple": "🍎",
    "banana": "🍌", "strawberry": "🍓", "watermelon": "🍉", "grape": "🍇",
    "bread": "🍞", "rice": "🍚", "noodle": "🍜", "sushi": "🍣",
    "taco": "🌮", "icecream": "🍦", "chocolate": "🍫", "candy": "🍬",

    # Activities & Sports
    "sports": "⚽", "football": "🏈", "basketball": "🏀", "tennis": "🎾",
    "swim": "🏊", "run": "🏃", "dance": "💃", "music": "🎵",
    "guitar": "🎸", "piano": "🎹", "art": "🎨", "book": "📚",
    "game": "🎮", "movie": "🎬", "travel": "✈️", "camping": "🏕️",
    "fishing": "🎣", "yoga": "🧘", "gym": "🏋️", "bike": "🚴",

    # Objects & Tech
    "phone": "📱", "computer": "💻", "camera": "📷", "car": "🚗",
    "house": "🏠", "money": "💰", "gift": "🎁", "key": "🔑",
    "lock": "🔒", "clock": "⏰", "rocket": "🚀", "robot": "🤖",
    "heart": "❤️", "broken": "💔", "diamond": "💎", "crown": "👑",
    "magic": "✨", "bomb": "💣", "flag": "🚩", "light": "💡",

    # People & Places
    "baby": "👶", "boy": "👦", "girl": "👧", "man": "👨",
    "woman": "👩", "family": "👪", "party": "🎉", "birthday": "🎂",
    "wedding": "💒", "school": "🏫", "hospital": "🏥", "city": "🏙️",
    "beach": "🏖️", "forest": "🌲", "farm": "🚜", "space": "🌌",

    # Common words
    "yes": "✅", "no": "❌", "ok": "👌", "good": "👍",
    "bad": "👎", "stop": "🛑", "go": "🟢", "new": "🆕",
    "hot": "🌶️", "cold": "🥶", "fast": "⚡", "slow": "🐌",
    "big": "🐘", "small": "🐜", "up": "⬆️", "down": "⬇️",
    "left": "⬅️", "right": "➡️", "back": "🔙", "top": "🔝",
    "win": "🏆", "lose": "😓", "help": "🆘", "warning": "⚠️",
    "question": "❓", "idea": "💡", "check": "✔️", "time": "⏳",
    "sleep": "😴", "eat": "🍽️", "work": "💼", "play": "🎯",
    "hello": "👋", "bye": "👋", "thanks": "🙏", "sorry": "🙇",
    "please": "🙏", "wow": "😮", "yay": "🎉", "oops": "😬",
}

# Reverse map: emoji → word
EMOJI_TO_WORD = {v: k for k, v in WORD_TO_EMOJI.items()}


def text_to_emoji(text: str) -> str:
    """Convert words in text to their emoji equivalents."""
    words = text.split()
    result = []
    for word in words:
        clean = re.sub(r'[^\w]', '', word).lower()
        if clean in WORD_TO_EMOJI:
            # Preserve surrounding punctuation
            punct_before = re.match(r'^([^\w]*)', word).group(1)
            punct_after = re.search(r'([^\w]*)$', word).group(1)
            result.append(f"{punct_before}{WORD_TO_EMOJI[clean]}{punct_after}")
        else:
            result.append(word)
    return ' '.join(result)


def emoji_to_text(text: str) -> str:
    """Convert emojis back to their text equivalents."""
    result = text
    for emoji, word in EMOJI_TO_WORD.items():
        result = result.replace(emoji, f"[{word}]")
    return result


def show_dictionary(filter_char: str = "") -> None:
    """Display the emoji dictionary, optionally filtered."""
    categories = {
        "😊 Emotions": ["happy", "sad", "angry", "love", "laugh", "cry", "wink", "cool",
                        "shocked", "confused", "tired", "sick", "crazy", "thinking", "nervous", "excited"],
        "🌳 Nature":   ["sun", "moon", "star", "rain", "snow", "fire", "water", "tree",
                        "flower", "rose", "earth", "mountain", "ocean", "cloud", "lightning", "rainbow"],
        "🐱 Animals":  ["cat", "dog", "bird", "fish", "lion", "tiger", "bear", "rabbit",
                        "fox", "wolf", "monkey", "elephant", "snake", "frog", "horse", "penguin"],
        "🍕 Food":     ["pizza", "burger", "cake", "coffee", "tea", "apple", "banana",
                        "strawberry", "watermelon", "bread", "rice", "sushi", "taco", "icecream"],
        "🏀 Sports":   ["football", "basketball", "tennis", "swim", "run", "dance", "music",
                        "guitar", "art", "book", "game", "movie", "travel", "yoga", "gym"],
        "💻 Tech":     ["phone", "computer", "camera", "car", "house", "money", "gift",
                        "rocket", "robot", "heart", "diamond", "crown", "magic", "light"],
        "👋 Common":   ["yes", "no", "ok", "good", "bad", "hot", "cold", "fast", "slow",
                        "win", "help", "hello", "bye", "thanks", "sorry", "wow", "yay"],
    }
    
    print("\n" + "═" * 60)
    print("           📖  EMOJI DICTIONARY")
    print("═" * 60)
    
    for cat, words in categories.items():
        if filter_char and not any(filter_char.lower() in w for w in words):
            continue
        print(f"\n  {cat}")
        print("  " + "─" * 50)
        row = []
        for word in words:
            if filter_char and filter_char.lower() not in word:
                continue
            if word in WORD_TO_EMOJI:
                row.append(f"{word:<13} {WORD_TO_EMOJI[word]}")
        # Print in 3 columns
        for i in range(0, len(row), 3):
            print("  " + "   |   ".join(row[i:i+3]))
    print("\n" + "═" * 60)


def interactive_mode() -> None:
    """Run the interactive emoji converter."""
    banner = """
╔══════════════════════════════════════════════════════════╗
║           🎨  EMOJI CONVERTER  🎨                       ║
║         Transform your words into emojis!               ║
╠══════════════════════════════════════════════════════════╣
║  Commands:                                               ║
║   1  →  Text → Emoji                                    ║
║   2  →  Emoji → Text                                    ║
║   3  →  View Dictionary                                  ║
║   4  →  Search Dictionary                               ║
║   5  →  Emoji Story Builder                             ║
║   q  →  Quit                                            ║
╚══════════════════════════════════════════════════════════╝
"""
    print(banner)

    while True:
        choice = input("\n🎯 Choose an option (1-5 or q): ").strip().lower()

        if choice == 'q':
            print("\n👋 Goodbye! Keep spreading the emoji love! 🎉\n")
            break

        elif choice == '1':
            print("\n📝 TEXT → EMOJI CONVERTER")
            print("   Tip: Use words like: happy, fire, star, cat, pizza...")
            text = input("   Enter text: ")
            if text.strip():
                result = text_to_emoji(text)
                print(f"\n   ✨ Result: {result}")
            else:
                print("   ⚠️  Please enter some text!")

        elif choice == '2':
            print("\n🔄 EMOJI → TEXT CONVERTER")
            text = input("   Paste emojis: ")
            if text.strip():
                result = emoji_to_text(text)
                print(f"\n   📝 Result: {result}")
            else:
                print("   ⚠️  Please enter some emojis!")

        elif choice == '3':
            show_dictionary()

        elif choice == '4':
            print("\n🔍 SEARCH DICTIONARY")
            keyword = input("   Search for: ").strip()
            if keyword:
                show_dictionary(keyword)
            else:
                print("   ⚠️  Please enter a search term!")

        elif choice == '5':
            story_builder()

        else:
            print("   ❓ Invalid option. Please choose 1-5 or q.")


def story_builder() -> None:
    """Interactive emoji story builder."""
    print("\n📖 EMOJI STORY BUILDER")
    print("   Build a story sentence by sentence.")
    print("   Type 'done' to finish or 'clear' to start over.\n")
    
    story_lines = []
    while True:
        line = input(f"   Line {len(story_lines)+1}: ").strip()
        if line.lower() == 'done':
            break
        elif line.lower() == 'clear':
            story_lines = []
            print("   🔄 Story cleared! Start again.\n")
            continue
        elif line:
            converted = text_to_emoji(line)
            story_lines.append(converted)
            print(f"   → {converted}")
    
    if story_lines:
        print("\n" + "═" * 60)
        print("   📜 YOUR EMOJI STORY:")
        print("═" * 60)
        for i, line in enumerate(story_lines, 1):
            print(f"   {i}. {line}")
        print("═" * 60)
        
        full_story = ' '.join(story_lines)
        save = input("\n   💾 Save story to file? (y/n): ").strip().lower()
        if save == 'y':
            filename = input("   Enter filename (without extension): ").strip() or "my_emoji_story"
            with open(f"{filename}.txt", 'w', encoding='utf-8') as f:
                f.write("🎨 MY EMOJI STORY\n")
                f.write("═" * 40 + "\n")
                for i, line in enumerate(story_lines, 1):
                    f.write(f"{i}. {line}\n")
            print(f"   ✅ Story saved to '{filename}.txt'!")
    else:
        print("   (No story to display)")


def demo_mode() -> None:
    """Show a quick demo of what the converter can do."""
    demos = [
        ("I love my cat and dog", "text"),
        ("The sun is hot and the moon is cool", "text"),
        ("We had pizza and coffee at the party", "text"),
        ("She is happy but he is sad", "text"),
    ]
    
    print("\n" + "═" * 60)
    print("         🎬  DEMO: Text → Emoji Conversion")
    print("═" * 60)
    for text, _ in demos:
        result = text_to_emoji(text)
        print(f"\n  Input : {text}")
        print(f"  Output: {result}")
    print("\n" + "═" * 60)


if __name__ == "__main__":
    args = sys.argv[1:]
    
    if "--demo" in args:
        demo_mode()
    elif "--dict" in args:
        show_dictionary()
    elif len(args) >= 2 and args[0] == "--convert":
        text = ' '.join(args[1:])
        print(f"Input:  {text}")
        print(f"Output: {text_to_emoji(text)}")
    else:
        interactive_mode()
