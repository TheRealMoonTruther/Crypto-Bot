import sys
sys.path.insert(1, r'C:\Users\dinis\OneDrive\Ambiente de Trabalho')
from free_vpn import FreePythonVPN
import time
import os
from os import walk
import re
from seleniumbase import SB
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support import expected_conditions
from stem import Signal
from stem.control import Controller
from selenium_stealth import stealth
import subprocess
import threading
import multiprocessing
from random_username.generate import generate_username
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
import socket
import random
from selenium.common.exceptions import NoSuchElementException, TimeoutException, InvalidSessionIdException, WebDriverException
import requests
import json
import urllib
import shutil
import urllib.request
from bs4 import BeautifulSoup
#from ovirtsdk.api import API
#from ovirtsdk.xml import params
from urllib.request import urlopen
from selenium_recaptcha_solver import RecaptchaSolver
from fake_useragent import UserAgent
import undetected_chromedriver as uc
import datetime
from selenium.webdriver.chrome.service import Service
import random
import subprocess
import time
from pathlib import Path
from datetime import datetime
import pyautogui

class referral_bot_tools:   
     
    def real_click(selector, driver):
        element = driver.find_element(By.CSS_SELECTOR, selector)

        location = element.location_once_scrolled_into_view
        size = element.size

        x = location["x"] + size["width"] / 2
        y = location["y"] + size["height"] / 2

        # Convert page coordinates to screen coordinates if necessary
        pyautogui.moveTo(x, y, duration=0.2)
        pyautogui.click()
    
    def rand_country_code():
        
        codes = ["af", "af-NA", "af-ZA", "agq", "agq-CM", "ak", "ak-GH", "am","am-ET", "ar", "ar-001", "ar-AE", "ar-BH", "ar-DJ", "ar-DZ","ar-EG", "ar-EH", "ar-ER", "ar-IL", "ar-IQ", "ar-JO", "ar-KM","ar-KW", "ar-LB", "ar-LY", "ar-MA", "ar-MR", "ar-OM", "ar-PS","ar-QA", "ar-SA", "ar-SD", "ar-SO", "ar-SS", "ar-SY", "ar-TD","ar-TN", "ar-YE", "as", "as-IN", "asa", "asa-TZ", "ast", "ast-ES","az", "az-Cyrl", "az-Cyrl-AZ", "az-Latn", "az-Latn-AZ", "bas","bas-CM", "be", "be-BY", "bem", "bem-ZM", "bez", "bez-TZ", "bg","bg-BG", "bm", "bm-ML", "bn", "bn-BD", "bn-IN", "bo", "bo-CN","bo-IN", "br", "br-FR", "brx", "brx-IN", "bs", "bs-Cyrl","bs-Cyrl-BA", "bs-Latn", "bs-Latn-BA", "ca", "ca-AD", "ca-ES","ca-FR", "ca-IT", "ccp", "ccp-BD", "ccp-IN", "ce", "ce-RU", "cgg","cgg-UG", "chr", "chr-US", "ckb", "ckb-IQ", "ckb-IR", "cs","cs-CZ", "cy", "cy-GB", "da", "da-DK", "da-GL", "dav", "dav-KE","de", "de-AT", "de-BE", "de-CH", "de-DE", "de-IT", "de-LI","de-LU", "dje", "dje-NE", "dsb", "dsb-DE", "dua", "dua-CM", "dyo","dyo-SN", "dz", "dz-BT", "ebu", "ebu-KE", "ee", "ee-GH", "ee-TG","el", "el-CY", "el-GR", "en", "en-001", "en-150", "en-AG","en-AI", "en-AS", "en-AT", "en-AU", "en-BB", "en-BE", "en-BI","en-BM", "en-BS", "en-BW", "en-BZ", "en-CA", "en-CC", "en-CH","en-CK", "en-CM", "en-CX", "en-CY", "en-DE", "en-DG", "en-DK","en-DM", "en-ER", "en-FI", "en-FJ", "en-FK", "en-FM", "en-GB","en-GD", "en-GG", "en-GH", "en-GI", "en-GM", "en-GU", "en-GY","en-HK", "en-IE", "en-IL", "en-IM", "en-IN", "en-IO", "en-JE","en-JM", "en-KE", "en-KI", "en-KN", "en-KY", "en-LC", "en-LR","en-LS", "en-MG", "en-MH", "en-MO", "en-MP", "en-MS", "en-MT","en-MU", "en-MW", "en-MY", "en-NA", "en-NF", "en-NG", "en-NL","en-NR", "en-NU", "en-NZ", "en-PG", "en-PH", "en-PK", "en-PN","en-PR", "en-PW", "en-RW", "en-SB", "en-SC", "en-SD", "en-SE","en-SG", "en-SH", "en-SI", "en-SL", "en-SS", "en-SX", "en-SZ","en-TC", "en-TK", "en-TO", "en-TT", "en-TV", "en-TZ", "en-UG","en-UM", "en-US", "en-US-POSIX", "en-VC", "en-VG", "en-VI","en-VU", "en-WS", "en-ZA", "en-ZM", "en-ZW", "eo", "es", "es-419","es-AR", "es-BO", "es-BR", "es-BZ", "es-CL", "es-CO", "es-CR","es-CU", "es-DO", "es-EA", "es-EC", "es-ES", "es-GQ", "es-GT","es-HN", "es-IC", "es-MX", "es-NI", "es-PA", "es-PE", "es-PH","es-PR", "es-PY", "es-SV", "es-US", "es-UY", "es-VE", "et","et-EE", "eu", "eu-ES", "ewo", "ewo-CM", "fa", "fa-AF", "fa-IR","ff", "ff-CM", "ff-GN", "ff-MR", "ff-SN", "fi", "fi-FI", "fil","fil-PH", "fo", "fo-DK", "fo-FO", "fr", "fr-BE", "fr-BF", "fr-BI","fr-BJ", "fr-BL", "fr-CA", "fr-CD", "fr-CF", "fr-CG", "fr-CH","fr-CI", "fr-CM", "fr-DJ", "fr-DZ", "fr-FR", "fr-GA", "fr-GF","fr-GN", "fr-GP", "fr-GQ", "fr-HT", "fr-KM", "fr-LU", "fr-MA","fr-MC", "fr-MF", "fr-MG", "fr-ML", "fr-MQ", "fr-MR", "fr-MU","fr-NC", "fr-NE", "fr-PF", "fr-PM", "fr-RE", "fr-RW", "fr-SC","fr-SN", "fr-SY", "fr-TD", "fr-TG", "fr-TN", "fr-VU", "fr-WF","fr-YT", "fur", "fur-IT", "fy", "fy-NL", "ga", "ga-IE", "gd","gd-GB", "gl", "gl-ES", "gsw", "gsw-CH", "gsw-FR", "gsw-LI", "gu","gu-IN", "guz", "guz-KE", "gv", "gv-IM", "ha", "ha-GH", "ha-NE","ha-NG", "haw", "haw-US", "he", "he-IL", "hi", "hi-IN", "hr","hr-BA", "hr-HR", "hsb", "hsb-DE", "hu", "hu-HU", "hy", "hy-AM","id", "id-ID", "ig", "ig-NG", "ii", "ii-CN", "is", "is-IS", "it","it-CH", "it-IT", "it-SM", "it-VA", "ja", "ja-JP", "jgo","jgo-CM", "jmc", "jmc-TZ", "ka", "ka-GE", "kab", "kab-DZ", "kam","kam-KE", "kde", "kde-TZ", "kea", "kea-CV", "khq", "khq-ML", "ki","ki-KE", "kk", "kk-KZ", "kkj", "kkj-CM", "kl", "kl-GL", "kln","kln-KE", "km", "km-KH", "kn", "kn-IN", "ko", "ko-KP", "ko-KR","kok", "kok-IN", "ks", "ks-IN", "ksb", "ksb-TZ", "ksf", "ksf-CM","ksh", "ksh-DE", "kw", "kw-GB", "ky", "ky-KG", "lag", "lag-TZ","lb", "lb-LU", "lg", "lg-UG", "lkt", "lkt-US", "ln", "ln-AO","ln-CD", "ln-CF", "ln-CG", "lo", "lo-LA", "lrc", "lrc-IQ","lrc-IR", "lt", "lt-LT", "lu", "lu-CD", "luo", "luo-KE", "luy","luy-KE", "lv", "lv-LV", "mas", "mas-KE", "mas-TZ", "mer","mer-KE", "mfe", "mfe-MU", "mg", "mg-MG", "mgh", "mgh-MZ", "mgo","mgo-CM", "mk", "mk-MK", "ml", "ml-IN", "mn", "mn-MN", "mr","mr-IN", "ms", "ms-BN", "ms-MY", "ms-SG", "mt", "mt-MT", "mua","mua-CM", "my", "my-MM", "mzn", "mzn-IR", "naq", "naq-NA", "nb","nb-NO", "nb-SJ", "nd", "nd-ZW", "nds", "nds-DE", "nds-NL", "ne","ne-IN", "ne-NP", "nl", "nl-AW", "nl-BE", "nl-BQ", "nl-CW","nl-NL", "nl-SR", "nl-SX", "nmg", "nmg-CM", "nn", "nn-NO", "nnh","nnh-CM", "nus", "nus-SS", "nyn", "nyn-UG", "om", "om-ET","om-KE", "or", "or-IN", "os", "os-GE", "os-RU", "pa", "pa-Arab","pa-Arab-PK", "pa-Guru", "pa-Guru-IN", "pl", "pl-PL", "ps","ps-AF", "pt", "pt-AO", "pt-BR", "pt-CH", "pt-CV", "pt-GQ","pt-GW", "pt-LU", "pt-MO", "pt-MZ", "pt-PT", "pt-ST", "pt-TL","qu", "qu-BO", "qu-EC", "qu-PE", "rm", "rm-CH", "rn", "rn-BI","ro", "ro-MD", "ro-RO", "rof", "rof-TZ", "ru", "ru-BY", "ru-KG","ru-KZ", "ru-MD", "ru-RU", "ru-UA", "rw", "rw-RW", "rwk","rwk-TZ", "sah", "sah-RU", "saq", "saq-KE", "sbp", "sbp-TZ", "se","se-FI", "se-NO", "se-SE", "seh", "seh-MZ", "ses", "ses-ML", "sg","sg-CF", "shi", "shi-Latn", "shi-Latn-MA", "shi-Tfng","shi-Tfng-MA", "si", "si-LK", "sk", "sk-SK", "sl", "sl-SI", "smn","smn-FI", "sn", "sn-ZW", "so", "so-DJ", "so-ET", "so-KE", "so-SO","sq", "sq-AL", "sq-MK", "sq-XK", "sr", "sr-Cyrl", "sr-Cyrl-BA","sr-Cyrl-ME", "sr-Cyrl-RS", "sr-Cyrl-XK", "sr-Latn", "sr-Latn-BA","sr-Latn-ME", "sr-Latn-RS", "sr-Latn-XK", "sv", "sv-AX", "sv-FI","sv-SE", "sw", "sw-CD", "sw-KE", "sw-TZ", "sw-UG", "ta", "ta-IN","ta-LK", "ta-MY", "ta-SG", "te", "te-IN", "teo", "teo-KE","teo-UG", "tg", "tg-TJ", "th", "th-TH", "ti", "ti-ER", "ti-ET","to", "to-TO", "tr", "tr-CY", "tr-TR", "tt", "tt-RU", "twq","twq-NE", "tzm", "tzm-MA", "ug", "ug-CN", "uk", "uk-UA", "ur","ur-IN", "ur-PK", "uz", "uz-Arab", "uz-Arab-AF", "uz-Cyrl","uz-Cyrl-UZ", "uz-Latn", "uz-Latn-UZ", "vai", "vai-Latn","vai-Latn-LR", "vai-Vaii", "vai-Vaii-LR", "vi", "vi-VN", "vun","vun-TZ", "wae", "wae-CH", "wo", "wo-SN", "xog", "xog-UG", "yav","yav-CM", "yi", "yi-001", "yo", "yo-BJ", "yo-NG", "yue","yue-Hans", "yue-Hans-CN", "yue-Hant", "yue-Hant-HK", "zgh","zgh-MA", "zh", "zh-Hans", "zh-Hans-CN", "zh-Hans-HK","zh-Hans-MO", "zh-Hans-SG", "zh-Hant", "zh-Hant-HK", "zh-Hant-MO","zh-Hant-TW", "zu", "zu-ZA"]
        
        return random.choice(codes)
    
    def email_driver(extension, binary_location, exec_path):    
        extension_path = extension
        
        options = webdriver.FirefoxOptions()
        options.add_argument("-headless")
        options.binary_location = binary_location
        service = Service(executable_path=exec_path)
        options.add_argument('--disable-blink-features=AutomationControlled')
        driver = webdriver.Firefox(options=options)
        driver.install_addon(extension_path, temporary=True)
        
        #Close Extension Welcome Page
        while len(driver.window_handles) <= 1:
            pass
        while len(driver.window_handles) > 1:
            driver.switch_to.window(driver.window_handles[1])
            time.sleep(1)
            driver.close()
            time.sleep(1)
            driver.switch_to.window(driver.window_handles[0])
            time.sleep(1)
                 
        return driver

    def get_email(driver):
        driver.get("https://email-fake.com/")
        
        email = ""
        attempt = 0
        while email == "":
            try: #Consent Button
                WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable((By.XPATH, "/html/body/div[7]/div[2]/div[2]/div[2]/div[2]/button[1]"))).click()
            except:
                pass
                
            try: #Change Email Button
                WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, ".tg > tbody:nth-child(1) > tr:nth-child(2) > td:nth-child(1) > a:nth-child(1) > button:nth-child(1)"))).click()
                time.sleep(1)
            except:
                pass
            
            try: #Get email Text
                email = WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located((By.ID, "email_ch_text"))).text
            except:
                pass
       
            attempt += 1
            if attempt > 50:
                break
                
        return email
  
    def freebitcoin_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):
        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        sucess = 0
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #--------------------------#
            #   FINGERPRINT SPOOFING   #
            #--------------------------#
            
            #Generate Random Country Code
            code = referral_bot_tools.rand_country_code()
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Proxy
            #FreePythonVPN.connect_vpn(["freebitco.in", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #------------------#
            #   START DRIVER   #
            #------------------#

            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            extension_path3 = os.path.abspath(extensions[2]) 
            
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            #Language
            options.add_experimental_option('prefs', {'intl.accept_languages': code})
            #Block Images and js
            prefs = {"profile.managed_default_content_settings.javascript": 2, "profile.managed_default_content_settings.images": 2}
            options.add_experimental_option("prefs", prefs)
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            #Load Extensions
            load_argument = f'--load-extension={extension_path1},{extension_path2},{extension_path3}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            #User Agent
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
        
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://freebitco.in/?op=home":
                
                #Close Extra Tabs
                tab1 = driver.window_handles[0]
                while len(driver.window_handles) > 1:           
                    tab2 = driver.window_handles[1]
                    driver.switch_to.window(tab2)
                    driver.close()
                driver.switch_to.window(tab1)
                
                try: #No Thanks Button           
                    driver.find_element(By.XPATH, "/html/body/div[14]/div[1]/div[2]/div/div[1]").click()
                    print("\nCREATE ACCOUNT: No Thanks Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Email
                    driver.find_element(By.ID, "signup_form_email").clear()
                    driver.find_element(By.ID, "signup_form_email").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Password
                    driver.find_element(By.ID, "signup_form_password").clear()
                    driver.find_element(By.ID, "signup_form_password").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                    
                time.sleep(10)
                
                try: #Register Button
                    driver.find_element(By.ID, "signup_button").click()
                    print("\nCAPTCHA: Register Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
            
                attempt += 1
                if attempt > 3:
                    attempt = 0
                    driver.refresh()
              
            #--------------------#
            #   REFERRAL BONUS   #
            #--------------------#
              
            verify = 0
            while verify == 0:
                    
                try: #Claim Button
                    element = driver.find_element(By.CSS_SELECTOR, "#free_play_form_button")
                    driver.execute_script("arguments[0].scrollIntoView();", element)
                    time.sleep(5)
                    element.click()
                    print("\nVERIFY: Claim Button Clicked")
                    time.sleep(5)
                except:
                    pass
                    
                try: #Sucess
                    driver.find_element(By.ID, "multiply_now_text").click()
                    verify = 1
                    end = 1
                    sucess += 1
                    print("\n\nSUCESS: " + str(sucess) + "\n\n")
                except:
                    pass
                try: #Sucess
                    driver.find_element(By.ID, "#wait > p:nth-child(3) > button").click()
                    verify = 1
                    end = 1
                    sucess += 1
                    print("\n\nSUCESS: " + str(sucess) + "\n\n")
                except:
                    pass
                    
                try: #Error
                    if "Someone has already played from this IP in the last hour." in driver.find_element(By.ID, "same_ip_error").text:
                        print("\nVERIFY: Same IP Error")
                        verify = 1
                        end = 1
                        sucess += 1
                        print("\n\nSUCESS: " + str(sucess) + "\n\n")
                except:
                    pass
                
                attempt += 1
                if attempt > 3:
                    attempt = 0
                    driver.refresh()
                
            driver.quit()
    
    def lightningearn_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):
        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #------------------#
            #   START DRIVER   #
            #------------------#
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            
            #Proxy
            FreePythonVPN.connect_vpn(["lightningearn.com", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #Start Browser
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            #options.add_argument("--proxy-server=socks5://127.0.0.1:9050")
            load_argument = f'--load-extension={extension_path1},{extension_path2}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
        
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://lightningearn.com/dashboard":
                name = generate_username(1)[0]

                try: #Email
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(1) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(1) > input:nth-child(2)").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Username
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > form > div:nth-child(2) > input").clear()
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > form > div:nth-child(2) > input").send_keys(name)
                    print("\nCREATE ACCOUNT: Username Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Password
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(3) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(3) > input:nth-child(2)").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Agree to Terms Button
                    if not driver.find_element(By.CSS_SELECTOR, "#terms").is_selected():
                        driver.find_element(By.CSS_SELECTOR, "#terms").click()
                        print("\nCAPTCHA: Agree to Terms Button Clicked")
                        time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                    
                time.sleep(10)
                
                try: #Register Button
                    driver.find_element(By.CSS_SELECTOR, "button.w-full").click()
                    print("\nCAPTCHA: Register Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
            
                if driver.current_url == "https://lightningearn.com/login":
                    driver.get(website_to_login)
                attempt += 1
                if attempt > 10:
                    print("\n\nFAIL\n\n")
                    attempt = 0
                    driver.refresh()
              
            #--------------------#
            #   REFERRAL BONUS   #
            #--------------------#
              
            attempt = 0
            verify = 0
            while verify == 0:
                
                time.sleep(5)
                
                try: #Dismiss Claimed x sucessfully Message
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-green-500\/10.border.border-green-500\/40.rounded-2xl.p-8.text-center.animate-pulse > button").click()
                    verify = 1
                    end = 1
                except:
                    pass
                
                try: #Faucet Page Link Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.grid.grid-cols-3.sm\:grid-cols-5.gap-3.mb-8 > a:nth-child(1)").click()
                    print("\nVERIFY: Faucet Page Link Button Clicked")
                except:
                    pass
                try: #Claim Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > button").click()
                    print("\nVERIFY: Claim Button Clicked")
                except:
                    pass
                try: #Claim Confirm Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > div.space-y-3 > button").click()
                    print("\nVERIFY: Claim Confirm Button Clicked")
                except:
                    pass
                
                attempt += 1
                if attempt > 15:
                    print("\n\nFAIL\n\n")
                    attempt = 0
                    driver.refresh()
                
            driver.quit()
    
    def tapcoin_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):
        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #------------------#
            #   START DRIVER   #
            #------------------#
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            
            #Proxy
            FreePythonVPN.connect_vpn(["tap-coin.de", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #Start Browser
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            #options.add_argument("--proxy-server=socks5://127.0.0.1:9050")
            load_argument = f'--load-extension={extension_path1},{extension_path2}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
        
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://lightningearn.com/dashboard":
                name = generate_username(1)[0]

                try: #Email
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(1) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(1) > input:nth-child(2)").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Username
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > form > div:nth-child(2) > input").clear()
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > form > div:nth-child(2) > input").send_keys(name)
                    print("\nCREATE ACCOUNT: Username Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Password
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(3) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, ".bg-gray-900 > div:nth-child(3) > input:nth-child(2)").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Agree to Terms Button
                    if not driver.find_element(By.CSS_SELECTOR, "#terms").is_selected():
                        driver.find_element(By.CSS_SELECTOR, "#terms").click()
                        print("\nCAPTCHA: Agree to Terms Button Clicked")
                        time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                    
                time.sleep(10)
                
                try: #Register Button
                    driver.find_element(By.CSS_SELECTOR, "button.w-full").click()
                    print("\nCAPTCHA: Register Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
            
                if driver.current_url == "https://lightningearn.com/login":
                    driver.get(website_to_login)
                attempt += 1
                if attempt > 10:
                    print("\n\nFAIL\n\n")
                    attempt = 0
                    driver.refresh()
              
            #--------------------#
            #   REFERRAL BONUS   #
            #--------------------#
              
            attempt = 0
            verify = 0
            while verify == 0:
                
                time.sleep(5)
                
                try: #Dismiss Claimed x sucessfully Message
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-green-500\/10.border.border-green-500\/40.rounded-2xl.p-8.text-center.animate-pulse > button").click()
                    verify = 1
                    end = 1
                except:
                    pass
                
                try: #Faucet Page Link Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.grid.grid-cols-3.sm\:grid-cols-5.gap-3.mb-8 > a:nth-child(1)").click()
                    print("\nVERIFY: Faucet Page Link Button Clicked")
                except:
                    pass
                try: #Claim Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > button").click()
                    print("\nVERIFY: Claim Button Clicked")
                except:
                    pass
                try: #Claim Confirm Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > div.space-y-3 > button").click()
                    print("\nVERIFY: Claim Confirm Button Clicked")
                except:
                    pass
                
                attempt += 1
                if attempt > 15:
                    print("\n\nFAIL\n\n")
                    attempt = 0
                    driver.refresh()
                
            driver.quit()
    
    def cointiply_cookie_banner(driver):
        try:
            WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#adroll_consent_accept"))).click()
            print("✅ Cookie accepted")
        except Exception as e:
            print("⚠️ No cookie banner found or already handled")
    
    def cointiply_captcha_solver(driver):
        selectors = [
            "altcha-widget input[type='checkbox']",
            "input[id^='captcha_code_checkbox']",
            "#welcome_bonus_modal altcha-widget"
        ]

        for selector in selectors:
            try:
                #sb.scroll_into_view(selector)
                time.sleep(1)  # better than time.sleep in SeleniumBase
                referral_bot_tools.real_click(selector, driver)
                time.sleep(2)
                print("\nCAPTCHA: Solved")
            except:
                pass
     
    def cointiply_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):

        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        sucess = 0
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #--------------------------#
            #   FINGERPRINT SPOOFING   #
            #--------------------------#
            
            #Generate Random Country Code
            code = referral_bot_tools.rand_country_code()
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Proxy
            #FreePythonVPN.connect_vpn(["freebitco.in", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #------------------#
            #   START DRIVER   #
            #------------------#

            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            extension_path3 = os.path.abspath(extensions[2]) 
            
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            #Language
            options.add_experimental_option('prefs', {'intl.accept_languages': code})
            #Block Images and js
            #prefs = {"profile.managed_default_content_settings.javascript": 2, "profile.managed_default_content_settings.images": 2}
            #options.add_experimental_option("prefs", prefs)
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            #Load Extensions
            load_argument = f'--load-extension={extension_path1},{extension_path2},{extension_path3}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            #User Agent
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
                    
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://cointiply.com/home":

                #Close Extra Tabs
                tab1 = driver.window_handles[0]
                while len(driver.window_handles) > 1:           
                    tab2 = driver.window_handles[1]
                    driver.switch_to.window(tab2)
                    driver.close()
                driver.switch_to.window(tab1)

                print(1)

                try: #Signup Button
                    driver.find_element("#kt_app_header_primary_container > div.app-navbar.gap-2 > a:nth-child(4)").click()
                    print("\nCREATE ACCOUNT: Signup Button Clicked")
                except:
                    pass

                name = generate_username(1)[0]
                try: #Username
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(4) > input").clear()
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(4) > input").send_keys(name)
                    print("\nCREATE ACCOUNT: Username Typed")
                except:
                    pass

                try: #Email
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(5) > input").clear()
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(5) > input").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Typed")
                except:                                     
                    pass

                try: #Password
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(6) > input").clear()
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(6) > input").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Typed")
                except:
                    pass

                try: #Confirm Password
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(7) > input").clear()
                    driver.find_element("#cointiply_sign_up_form > div:nth-child(7) > input").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Confirm Password Typed")
                except:
                     pass

                time.sleep(2)
                referral_bot_tools.cointiply_captcha_solver(driver)
                time.sleep(2)

                try: #Create Account Button
                    driver.find_element("#cointiply_sign_up_form > div.d-grid.mb-10 > button").click()
                    time.sleep(5)
                    print("\nCREATE ACCOUNT: Create Account Button Clicked")
                except:
                    pass

                attempt += 1 
                if attempt > 3: 
                    driver.refresh() 
                    email = referral_bot_tools.get_email(email_driver)
                    attempt = 0 

    
            end1 = 0 
            end2 = 0 
            end3 = 0 
            while end1 == 0 or end2 == 0 or end3 == 0: 
                
                #-------------------------# 
                #   SELECT BONUS REWARD   # 
                #-------------------------# 
                
                attempt = 0 
                while end1 == 0 and driver.current_url != "https://cointiply.com/login": 

                    referral_bot_tools.cointiply_cookie_banner(driver) 
                    
                    try: #Skip Introduction 
                        driver.find_element(skip_intro).click() 
                        print("\nINTRODUCTION: Introduction Skiped") 
                    except: 
                        pass 
                    
                    if driver.current_url != "https://cointiply.com/missions?intent=active": 
                        driver.get("https://cointiply.com/missions?intent=active") 
                        driver.refresh() 
                    
                    try: #Claim Reward Button 
                        element = driver.find_element("#kt_app_content > div > div > div.col-12 > div:nth-child(3) > div.col-12 > div > div > div > div.mb-3.mt-5 > a").click()
                        driver.execute_script("arguments[0].scrollIntoView();", element)
                        element.click()
                        print("\nREWARD 1: Claim Reward Button Clicked") 
                    except: 
                        pass 
                    
                    try: #Select Right Reward Button 
                        driver.find_element("#welcome_bonus_modal > div > div > div.modal-body.p-4.modal-scroll > div > div > div > div > div:nth-child(2) > input").click() 
                        print("\nREWARD 1: 5 Free Spins Reward Button Clicked") 
                    except: 
                        pass 
                    
                    try: #Select Right Reward Button 2 
                        driver.find_element("#welcome_bonus_modal > div > div > div.modal-body.p-4.modal-scroll > div > div > div > div > div:nth-child(2) > label").click() 
                        print("\nREWARD 1: 5 Free Spins Reward Button 2 Clicked") 
                    except: 
                        pass 
                    
                    try: #Reward Continue Button 
                        driver.find_element("#welcome_bonus_modal > div > div > div.modal-body.p-4.modal-scroll > div > div > div > div > div.d-flex.justify-content-around.mt-5 > button").click() 
                        print("\nREWARD 1: Continue Button Clicked") 
                    except: 
                        pass 
                     
                    referral_bot_tools.cointiply_captcha_solver(driver) 
                    time.sleep(5) 
                    
                    try: #Reward Confirm Button 
                        driver.find_element("#welcome_bonus_modal > div > div > div.modal-body.p-4.modal-scroll > div > div > div > div > div.d-flex.justify-content-around.mt-5 > button.btn.btn-primary").click() 
                        print("\nREWARD 1: Confirm Button Clicked") 
                    except: 
                        pass 
                    
                    try: #Reward Okay Button 
                        driver.find_element("#kt_body > div.swal2-container.swal2-center.swal2-backdrop-show > div > div.swal2-actions > button.swal2-confirm.btn.btn-success.swal2-styled").click() 
                        end1 = 1 
                        print("\nREWARD 1: Okay Button Clicked") 
                    except: 
                        pass 
                    
                    attempt += 1 
                    if attempt > 20: 
                        driver.get("https://cointiply.com/missions?intent=active") 
                        driver.refresh() 
                        attempt = 0 
                        
                #-----------------# 
                #   MYSTERY BOX   # 
                #-----------------# 
                    
                attempt = 0 
                while end2 == 0 and driver.current_url != "https://cointiply.com/login": 
                    
                    if driver.current_url != "https://cointiply.com/missions?intent=active": 
                        driver.get("https://cointiply.com/missions?intent=active") 
                    
                    try: #Select Mystery Box Button 
                        driver.find_element("#kt_app_content > div > div > div.col-12 > div.card.h-lg-100 > div.card-body.p-2 > div > div:nth-child(3) > div.d-flex.flex-stack.p-6 > div > div.d-flex.align-items-center.min-w-125px > div.m-0.d-none.d-md-block > a").click() 
                        print("\nMYSTERY BOX: Myster Box Button Clicked") 
                    except: 
                        pass 
                    
                        try: #Claim Reward Button 
                            driver.find_element("#box-1").click() 
                            end2 = 1 
                            print("\nMYSTERY BOX: Claim Button Clicked") 
                        except: 
                            pass 
                        
                        referral_bot_tools.cointiply_captcha_solver(driver) 
                        
                        attempt += 1 
                        if attempt > 3: 
                            driver.get("https://cointiply.com/missions?intent=active") 
                            driver.refresh() 
                            attempt = 0 
                        
                #--------------------# 
                #   SPIN THE WHEEL   # 
                #--------------------# 
                
                attempt = 0 
                while end3 == 0 and driver.current_url != "https://cointiply.com/login": 
                    
                    if driver.current_url != "https://cointiply.com/missions?intent=active": 
                        driver.get("https://cointiply.com/missions?intent=active") 
                        driver.refresh() 
                        
                    try: #Select Reward Button 
                        driver.find_element("#kt_app_content > div > div > div.col-12 > div.card.h-lg-100 > div.card-body.p-2 > div > div:nth-child(1) > div.d-flex.flex-stack.p-6 > div > div.d-flex.align-items-center.min-w-125px > div.m-0.d-none.d-md-block > a").click() 
                        print("\nSPIN THE WHEEL: Spin The Wheel Button Clicked") 
                    except: 
                        pass 
                    
                    try: #Select Reward Button 2 
                        driver.find_element("#kt_app_content > div > div > div.col-12 > div.card.h-lg-100 > div.card-body.p-2 > div > div:nth-child(2) > div.d-flex.flex-stack.p-6 > div > div.d-flex.align-items-center.min-w-125px > div.m-0.d-none.d-md-block > a").click() 
                        print("\nSPIN THE WHEEL: Spin The Wheel Button 2 Clicked") 
                    except: 
                        pass 
                    
                    try: #Claim Reward Button 
                        driver.find_element(claim_button).click() 
                        print("\nSPIN THE WHEEL: Claim Button Clicked") 
                    except: 
                        pass 
                    
                    referral_bot_tools.cointiply_captcha_solver(driver) 
                    
                    try: #Out of Spins/Boxes 
                        driver.find_element("#kt_body > div.swal2-container.swal2-center.swal2-backdrop-show > div > div.swal2-actions > button.swal2-confirm.btn.btn-success.swal2-styled").click() 
                        end3 = 1 
                        print("\nSPIN THE WHEEL: Out of Spins/Boxes Button Clicked") 
                    except: 
                        pass 
                        
                    attempt += 1        
                    if attempt > 3: 
                        driver.get("https://cointiply.com/missions?intent=active") 
                        driver.refresh()
                        attempt = 0
    
    def btclux_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):
        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #------------------#
            #   START DRIVER   #
            #------------------#
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            
            #Proxy
            #FreePythonVPN.connect_vpn(["btclux.io", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #Start Browser
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            #options.add_argument("--proxy-server=socks5://127.0.0.1:9050")
            load_argument = f'--load-extension={extension_path1},{extension_path2}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
        
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://lightningearn.com/dashboard":
                name = generate_username(1)[0]

                #Close Extra Tabs
                tab1 = driver.window_handles[0]
                while len(driver.window_handles) > 1:           
                    tab2 = driver.window_handles[1]
                    driver.switch_to.window(tab2)
                    driver.close()
                driver.switch_to.window(tab1)

                try: #Sign Up Button
                    driver.find_element(By.CSS_SELECTOR, "#__next > div.page_container.landing-page-shell > div.landing-hero-full > div > div > div > div > div.landing-cta-row > a:nth-child(1)").click()
                    print("\nCREATE ACCOUNT: Sign Up Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Username
                    driver.find_element(By.CSS_SELECTOR, "#username").clear()
                    driver.find_element(By.CSS_SELECTOR, "#username").send_keys(name)
                    print("\nCREATE ACCOUNT: Username Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Email
                    driver.find_element(By.CSS_SELECTOR, "#user_email").clear()
                    driver.find_element(By.CSS_SELECTOR, "#user_email").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Password
                    driver.find_element(By.CSS_SELECTOR, "#password").clear()
                    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Confirm Password
                    driver.find_element(By.CSS_SELECTOR, "#rpassword").clear()
                    driver.find_element(By.CSS_SELECTOR, "#rpassword").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Confirm Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                    
                time.sleep(10)
                
                try: #Register Button
                    driver.find_element(By.CSS_SELECTOR, "#process_signup > span").click()
                    print("\nCREATE ACCOUNT: Register Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass

                attempt += 1
                if attempt > 3:
                    driver.refresh()
                    email = referral_bot_tools.get_email(email_driver)
                    attempt = 0
              
            #--------------------#
            #   REFERRAL BONUS   #
            #--------------------#
              
            attempt = 0
            verify = 0
            while verify == 0:
                
                time.sleep(5)
                
                try: #Dismiss Claimed x sucessfully Message
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-green-500\/10.border.border-green-500\/40.rounded-2xl.p-8.text-center.animate-pulse > button").click()
                    verify = 1
                    end = 1
                except:
                    pass
                
                try: #Faucet Page Link Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.grid.grid-cols-3.sm\:grid-cols-5.gap-3.mb-8 > a:nth-child(1)").click()
                    print("\nVERIFY: Faucet Page Link Button Clicked")
                except:
                    pass
                try: #Claim Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > button").click()
                    print("\nVERIFY: Claim Button Clicked")
                except:
                    pass
                try: #Claim Confirm Button
                    driver.find_element(By.CSS_SELECTOR, "body > div.flex-1 > div > div > div.bg-gray-900.border.border-gray-800.rounded-2xl.p-6 > div.space-y-3 > button").click()
                    print("\nVERIFY: Claim Confirm Button Clicked")
                except:
                    pass
                
                attempt += 1
                if attempt > 15:
                    print("\n\nFAIL\n\n")
                    attempt = 0
                    driver.refresh()
                
            driver.quit()
            
    def bitcoearn_reward(website_to_login, extensions, chrome_version, folder_path, adblock_path, firefox_path, geckodriver_path, index_path, vpn_folder, conf_path, conf_name, headless=False):
        
        try:
            os.system("taskkill /im chrome.exe /f >nul 2>&1")
        except:
            pass
        
        email_driver = referral_bot_tools.email_driver(adblock_path, firefox_path, geckodriver_path)
    
        while True:
            
            #---------------#
            #   GET EMAIL   #
            #---------------#
            email = referral_bot_tools.get_email(email_driver)
            
            #------------------#
            #   START DRIVER   #
            #------------------#
            
            #Generate a random User-Agent
            user_agent = UserAgent().random
            
            #Load Extensions
            extension_path1 = os.path.abspath(extensions[0]) 
            extension_path2 = os.path.abspath(extensions[1]) 
            
            #Proxy
            FreePythonVPN.connect_vpn(["freebitco.in", "whatismyipaddress.com"], index_path, vpn_folder, conf_path, conf_name)
            
            #Start Browser
            options = uc.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
            options.add_argument("--disable-background-timer-throttling")
            options.add_argument("--disable-backgrounding-occluded-windows")
            options.add_argument("--disable-infobars")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-renderer-backgrounding")
            options.add_argument('--disable-features=DisableLoadExtensionCommandLineSwitch')
            load_argument = f'--load-extension={extension_path1},{extension_path2}'
            options.add_argument(load_argument)
            options.page_load_strategy = 'none' 
            options.add_argument(f"user-agent={user_agent}")
            driver = uc.Chrome(options=options, version_main=chrome_version)
            driver.set_page_load_timeout(20)
            driver.maximize_window()

            o = 0
            while o == 0:
                try:
                    driver.get(website_to_login)
                    o = 1
                except TimeoutException as e:
                    print("\n\n")
                    print(f"[Timeout] {e}")
                except WebDriverException as e:
                    print("\n\n")
                    print(f"[Connection Error] {e.msg}")
        
            #--------------------#
            #   CREATE ACCOUNT   #
            #--------------------#
            
            attempt = 0
            while driver.current_url != "https://bitcoearn.com/user/dashboard":
                name = generate_username(1)[0]

                #Close Extra Tabs
                tab1 = driver.window_handles[0]
                while len(driver.window_handles) > 1:           
                    tab2 = driver.window_handles[1]
                    driver.switch_to.window(tab2)
                    driver.close()
                driver.switch_to.window(tab1)

                try: #Sign Up Button                      
                    driver.find_element(By.CSS_SELECTOR, "a.gap-x-2:nth-child(1)").click()
                    print("\nCREATE ACCOUNT: Sign Up Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Username
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(2) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(2) > input:nth-child(2)").send_keys(name)
                    print("\nCREATE ACCOUNT: Username Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Email
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(3) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(3) > input:nth-child(2)").send_keys(email)
                    print("\nCREATE ACCOUNT: Email Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                try: #Password
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(4) > input:nth-child(2)").clear()
                    driver.find_element(By.CSS_SELECTOR, "div.form-group:nth-child(4) > input:nth-child(2)").send_keys("A1ssssss!")
                    print("\nCREATE ACCOUNT: Password Filled")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass
                    
                time.sleep(10)
                
                try: #Register Button
                    driver.find_element(By.CSS_SELECTOR, ".btn-primary").click()
                    print("\nCREATE ACCOUNT: Register Button Clicked")
                    time.sleep(random.uniform(1.5, 4))
                except:
                    pass

                attempt += 1
                if attempt > 3:
                    driver.refresh()
                    email = referral_bot_tools.get_email(email_driver)
                    attempt = 0
              
            #--------------------#
            #   REFERRAL BONUS   #
            #--------------------#
              
            attempt = 0
            verify = 0
            while verify == 0:
                
                time.sleep(5)
                
                try: #Continue to Website
                    driver.find_element(By.CSS_SELECTOR, "#adblock-message > div > button").click()
                    print("\nVERIFY: Continue to Website Button Clicked")
                except:
                    pass
                
                try: #Faucet Page Link Button
                    driver.find_element(By.CSS_SELECTOR, "#sidebar > ul > li:nth-child(3) > a").click()
                    print("\nVERIFY: Faucet Page Link Button Clicked")
                except:
                    pass
                try: #Claim Button
                    driver.find_element(By.CSS_SELECTOR, "body > div > div > div > div > div.bonus-wrapper > div > div:nth-child(1) > div > div > button").click()
                    time.sleep(20)
                    verify = 1
                    print("\nVERIFY: Claim Button Clicked")
                except:
                    pass
                
                attempt += 1
                if attempt > 15:
                    attempt = 0
                    driver.refresh()
                
            driver.quit()