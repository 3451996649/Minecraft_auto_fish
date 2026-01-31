import cv2,pyautogui,time
while True:
    pyautogui.screenshot(region=(1362/2,730/2,1360/2,730/2)).save('screenshot.png')#截取右下角图片
    template = cv2.imread('2.png')#加载模板图片
    screenshot = cv2.imread('screenshot.png')#加载截图图片
    match = cv2.matchTemplate(screenshot,template,cv2.TM_SQDIFF_NORMED)#匹配图片
    if cv2.minMaxLoc(match)[0] < 0.4:#判断相似程度
        pyautogui.click(button='right')#右键
        time.sleep(1.5)#等待1.5秒
        pyautogui.click(button='right')#右键
        print("收杆成功")
    else:
        print("识别失败")