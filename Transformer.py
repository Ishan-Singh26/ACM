import re
from dateutil import parser
def emojier(text):
    replacement = {
    "happy": "😊",
    "sad": "😢",
    "love": "❤",
    "angry": "😡",
    "laugh": "😂",
    "wink": "😉",
    "thinking": "🤔",
    "shocked": "😲",
    "cool": "😎",
    "cry": "😭",
    "party": "🥳",
    "fire": "🔥",
    "star": "⭐",
    "clap": "👏",
    "nice": "👌",
    "like": "👍",
    "dislike": "👎",
    "pray": "🙏",
    "strong": "💪",
    "pizza": "🍕",
    "burger": "🍔",
    "coffee": "☕",
    "python": "🐍",
    "dog": "🐶",
    "cat": "🐱",
    "rose": "🌹",
    "sun": "☀",
    "moon": "🌙",
    "world": "🌍",
    "rocket": "🚀",
    "car": "🚗",
    "plane": "✈️",
    "gift": "🎁",
    "book": "📖",
    "pen": "🖊",
    "computer": "💻",
    "phone": "📱",
    "money": "💰",
    "crown": "👑"
    }
    words = text.split()
    n = 0

    for i in range(0,len(words)):
        Caps = words[i].lower()
        if Caps in replacement:
            words[i] = replacement[Caps]

    statement = " ".join(words)
    redacted = re.sub(r"\d{8,}", "REDACTED", statement)
    def Dater(text):
            date_obj = parser.parse(text, dayfirst=True)  

            day = date_obj.day

            if 11 <= day <= 13:
                suffix = "th"
            elif day%10 == 1:
                suffix = 'st'
            elif day%10 == 2:
                suffix = 'nd'
            elif day%10 == 3:
                suffix = 'rd'
            else:
                suffix = 'th'
            try:
                return str(date_obj.strftime(f"%-d{suffix} %B %Y"))
            except:
                return str(date_obj.strftime(f"%-d{suffix} %B %Y"))
    dates = re.findall(r"\d{1,2}/\d{1,2}/\d{4}",text) 
    for date in dates:
        final_text = re.sub(r"\d{1,2}/\d{1,2}/\d{4}",Dater(date),date)
        redacted = redacted.replace(date,final_text)
    dates = re.findall(r"\d{1,2}-\d{1,2}-\d{4}",text) 
    for date in dates:
        final_text = re.sub(r"\d{1,2}-\d{1,2}-\d{4}",Dater(date),date)
        redacted = redacted.replace(date,final_text)
    print(redacted)
text = input("Enter text: ")
emojier(text)