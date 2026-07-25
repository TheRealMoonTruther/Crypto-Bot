import sys
sys.path.insert(1, r'C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001')
from BotingTools import referral_bot_tools
import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
#import undetected_chromedriver as uc
import nodriver as uc
from selenium.webdriver.common.by import By
from fake_useragent import UserAgent
from selenium.common.exceptions import WebDriverException, TimeoutException
import chromedriver_autoinstaller

if __name__ == "__main__":
    
    extensions = [r'C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\Canvas-Blocker-Fingerprint-Protect-Chrome-Web-Store', r'C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\Bye-Bye-Cookie-Banners-—-Cookie-Consent-Automator-Chrome-Web-Store', r'C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\Adblock-Plus-free-ad-blocker-Chrome-Web-Store', r'C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\NopeCHA']
    #website_to_login = "https://lightningearn.com/register?ref=vKW1bEx4kEQ"
    #website_to_login = "https://tap-coin.de/refer/user/73000"
    #website_to_login = "https://freebitco.in/?r=56046961"
    website_to_login = "https://cointiply.mobi/315J1n"
    #website_to_login = "https://amiunique.org/fingerprint"
    #website_to_login = "https://btclux.io/?ref=FatGod"
    #website_to_login = "https://bitcoearn.com/i/27878"
    chrome_version = 137
    headless = False
    
    #referral_bot_tools.cointiply_reward(website_to_login, extensions, chrome_version, r"C:\Program Files\TgeBrowser\TgeBrowser.exe", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\VPN2", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\adblock_plus-4.32.6.xpi", r"C:\Program Files\Mozilla Firefox\firefox.exe", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\geckodriver.exe", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\index.txt", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\VPN2", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\wg0", "wg0", headless)
    referral_bot_tools.cointiply_reward(website_to_login, extensions, chrome_version, r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\VPN2", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\drive-download-20260206T233920Z-1-001\Extensions\adblock_plus-4.32.6.xpi", r"C:\Program Files\Mozilla Firefox\firefox.exe", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\geckodriver.exe", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\index.txt", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\VPN2", r"C:\Users\dinis\OneDrive\Ambiente de Trabalho\M-20251013T163859Z-1-001\M\wg0", "wg0", headless)