
import pyautogui
import time
import pyperclip
from openai import OpenAI

client = OpenAI(api_key="PUT YOUR KEYLCkdFg1eNH9AHl2XtDCVFibzhXZN3KMOIOT-RsVJn4_W9T7eiKF3lIbwsT3BlbkFJgAoK6zy21_bWFqIh1edZQy4kqsQPHrYVKJmemgqgOToVRB3v3vcIaOHHwDIuxAR2ihBwkJle4A",)

def is_last_message_from_sender(chat_log, sender_name="mummy"):
    # Split the chat log into individual messages
    messages = chat_log.strip().split("/2025] ")[-1]
    if sender_name in messages:
        return True 
    return False


# Step 1: Click inside browser window (Chrome)
pyautogui.click(564, 25)  # Adjust this to real chat content area
time.sleep(1)

while True:
    time.sleep(2)

    # Step 2: Select text (adjust coordinates to match actual chat window)
    pyautogui.moveTo(370, 189)
    pyautogui.dragTo(703, 830, duration=2.0, button='left')
    time.sleep(1.5)

    # Step 3: Copy selected text to clipboard (macOS = command)
    pyautogui.hotkey('command', 'c')
    time.sleep(1.5)
    pyautogui.click(401,277)

    # Step 4: Paste from clipboard
    text = pyperclip.paste()
    print(text)
    
    if (is_last_message_from_sender(text)):
        completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a person named Naruto who speaks hindi as well as english. You are from India and you are a coder. You analyze chat history and roast people in a funny way. Output should be the next chat response (text message only)"},
            {"role": "user", "content": text}
    ]
    )
    response= (completion.choices[0].message.content)
    pyperclip.copy(response)
    # Step 5: Click at coordinates (1808, 1328)
    pyautogui.click(472,864)
    time.sleep(1)  # Wait for 1 second to ensure the click is registered

    # Step 6: Paste the text
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)  # Wait for 1 second to ensure the paste command is completed
    # Step 7: Press Enter
    pyautogui.press('enter')
