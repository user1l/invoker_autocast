import pyautogui
import keyboard
import time
#delay
pyautogui.PAUSE = 0.05
pyautogui.FAILSAFE = False
####################
def vetra():
    pyautogui.press('w')
    pyautogui.press('w')
    pyautogui.press('q')
    pyautogui.press("r")
    pyautogui.press('d')
def sunstrike():
    pyautogui.press('e')
    pyautogui.press('e')
    pyautogui.press('e')
    pyautogui.press("r")
    pyautogui.press('d')
def emp():
    pyautogui.press('w')
    pyautogui.press('w')
    pyautogui.press('w')
    pyautogui.press("r")
    pyautogui.press('d') 
def blast():
    pyautogui.press('q')
    pyautogui.press('w')
    pyautogui.press('e')
    pyautogui.press("r")
    pyautogui.press('d')  
def inviz():
    pyautogui.press('q')
    pyautogui.press('q')
    pyautogui.press('w')
    pyautogui.press("r")
    pyautogui.press('d')
def icewall():
    pyautogui.press('q')
    pyautogui.press('q')
    pyautogui.press('e')
    pyautogui.press("r")
    pyautogui.press('d')
def meteor():
    pyautogui.press('e')
    pyautogui.press('e')
    pyautogui.press('w')
    pyautogui.press("r")
    pyautogui.press('d')
def coldsnap():
    pyautogui.press('q')
    pyautogui.press('q')
    pyautogui.press('q')
    pyautogui.press("r")
    pyautogui.press('d')
def forge():
    pyautogui.press('e')
    pyautogui.press('e')
    pyautogui.press('q')
    pyautogui.press("r")
    pyautogui.press('d')
def alacrity():
    pyautogui.press('w')
    pyautogui.press('w')
    pyautogui.press('e')
    pyautogui.press("r")
    x, y = pyautogui.position()
    pyautogui.moveTo(530, 990)  
    pyautogui.press('d')
    pyautogui.moveTo(x, y)
####################
def main():
    while True:

        #example
        if keyboard.is_pressed('1'):
            vetra() 
            time.sleep(2)
            sunstrike()
            emp()
            icewall()
            meteor()
            blast()
            alacrity()  
            forge()
        #example2
        if keyboard.is_pressed('2'):
            coldsnap()
            forge()
            vetra() 
            sunstrike()
            emp()
            icewall()
            time.sleep(0.8)
            meteor()
            alacrity()
            blast()
            inviz()

            #placeholders
        if keyboard.is_pressed('3'):
            pass
        if keyboard.is_pressed('4'):
            pass
  
        if keyboard.is_pressed('5'):
            pass

if __name__ == "__main__":
    main()
    