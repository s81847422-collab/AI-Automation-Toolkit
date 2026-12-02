topic = input("Enter video topic: ")
hook = input("Enter opening hook: ")
body = input("Enter main script: ")
cta = input("Enter call to action: ")

script = f"""
TITLE: {topic}

[HOOK]
{hook}

[MAIN CONTENT]
{body}

[CALL TO ACTION]
{cta}
"""

with open("youtube_script.txt", "w", encoding="utf-8") as file:
    file.write(script)

print(script)
print("Script saved successfully!")
