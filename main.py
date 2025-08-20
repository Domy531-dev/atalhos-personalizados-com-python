import pyautogui
import keyboard
import time

# criar uma fução 
def tarefa():
    time.sleep(1)
    # entrar no  WhatsApp
    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write("WhatsApp")
    pyautogui.press("enter")
    time.sleep(2)
    
    # abrir todas as convesas do whatsApp

# associar essa função a uma combinação de tlecas
keyboard.add_hotkey("ctrl+alt+a", tarefa)

keyboard.wait("esc")