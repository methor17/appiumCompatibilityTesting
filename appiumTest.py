from appium import webdriver
from appium.options.android import UiAutomator2Options

options = UiAutomator2Options()

options.set_capability("platformName", "Android")
options.set_capability("automationName", "UiAutomator2")

options.set_capability(
    "deviceName",
    "emulator-5554"
)

options.set_capability(
    "app",
    r"C:\Users\User\Downloads\Telegram Desktop\APK_UAT_B_2.3_AWS (1).apk"
)

options.set_capability(
    "appActivity",
    ".MainActivity"
)

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

print("Application Opened")

driver.quit()