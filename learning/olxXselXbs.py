# from selenium import webdriver
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# # Open Chrome Browser
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # Open Website
# driver.get("https://www.python.org")

# # Check title
# assert "Python" in driver.title

# # Find search box

# elem = driver.find_element(By.NAME, "q")

# # Clear search box
# elem.clear()

# # Type text
# elem.send_keys("pycon")

# # Press Enter
# elem.send_keys(Keys.RETURN)

# # Check result
# assert "No results found." not in driver.page_source

# # Wait for 6 seconds
# time.sleep(6)

# # Close browser
# driver.quit()
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from webdriver_manager.chrome import ChromeDriverManager

# import time

# # User input
# product_name = input("Enter product name: ")

# # Chrome open
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # Window maximize
# driver.maximize_window()

# # Open OLX
# driver.get("https://www.olx.com.pk/")

# # Wait until search box appears
# wait = WebDriverWait(driver, 20)

# search_box = wait.until(
#     EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'Find Cars')]"))
# )

# # Click on search box
# search_box.click()

# # Clear existing text
# search_box.clear()

# # Type product name
# search_box.send_keys(product_name)

# # Press ENTER
# search_box.send_keys(Keys.RETURN)

# # Wait for results
# time.sleep(5)

# # Scrape products
# products = driver.find_elements(By.CSS_SELECTOR, "[data-aut-id='itemBox']")

# print("\n========= PRODUCTS =========\n")

# for product in products:

#     try:
#         title = product.find_element(By.CSS_SELECTOR, "[data-aut-id='itemTitle']").text
#     except:
#         title = "No Title"

#     try:
#         price = product.find_element(By.CSS_SELECTOR, "[data-aut-id='itemPrice']").text
#     except:
#         price = "No Price"

#     try:
#         location = product.find_element(By.CSS_SELECTOR, "[data-aut-id='item-location']").text
#     except:
#         location = "No Location"

#     print("Title:", title)
#     print("Price:", price)
#     print("Location:", location)
#     print("-" * 50)

# input("Press Enter to close browser...")

# driver.quit()
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# # User input
# product_name = input("Enter product name: ")

# # Open Chrome
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # Maximize window
# driver.maximize_window()

# # Open OLX
# driver.get("https://www.olx.com.pk/")

# # Wait
# wait = WebDriverWait(driver, 20)

# # =========================
# # FIND REAL SEARCH BOX
# # =========================

# search_boxes = wait.until(
#     EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
# )

# # Usually second input is product search
# search_box = search_boxes[1]

# # Click search box
# search_box.click()

# # Clear text
# search_box.clear()

# # Type product
# search_box.send_keys(product_name)

# time.sleep(1)

# # Press ENTER
# search_box.send_keys(Keys.RETURN)

# print("Searching...")

# # Wait for results
# time.sleep(6)

# # =========================
# # OPEN SORT DROPDOWN
# # =========================

# try:
#     sort_button = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "//*[contains(text(),'Sort by')]")
#         )
#     )

#     sort_button.click()

#     print("Sort dropdown opened")

#     time.sleep(2)

# except Exception as e:
#     print("Sort dropdown not found")
#     print(e)

# # =========================
# # SELECT LOW TO HIGH
# # =========================

# try:
#     low_price = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "//*[contains(text(),'Price: Low to High')]")
#         )
#     )

#     low_price.click()

#     print("Low price sorting selected")

# except Exception as e:
#     print("Low price option not found")
#     print(e)

# time.sleep(10)

# driver.quit()
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import json

# # CONFIGURATION PARAMETERS
# query = "cd 70"
# min_price_val = "70000"
# max_price_val = "150000"

# options = webdriver.ChromeOptions()
# options.add_argument("--disable-blink-features=AutomationControlled")

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
# driver.maximize_window()
# wait = WebDriverWait(driver, 20)

# def safe_type_and_enter(xpath_selector, input_value, description_text):
#     """Locates an element fresh right before typing to completely prevent stale reference crashes."""
#     for attempt in range(3):
#         try:
#             element = wait.until(EC.presence_of_element_located((By.XPATH, xpath_selector)))
#             driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#             time.sleep(1)
#             driver.execute_script("arguments[0].click();", element)
#             driver.execute_script("arguments[0].focus();", element)
            
#             # Wipe clear any old placeholder numbers
#             element.send_keys(Keys.CONTROL + "a")
#             element.send_keys(Keys.DELETE)
#             time.sleep(0.5)
            
#             element.send_keys(input_value)
#             time.sleep(0.5)
#             element.send_keys(Keys.ENTER)
#             return True
#         except Exception:
#             time.sleep(2)  # Wait for page structural shift to quiet down
#     raise Exception(f"Failed to fill input field for {description_text} after 3 attempts.")

# # =========================================================================
# # STEP 1: LOAD TARGET REGIONAL MARKETPLATE DIRECTLY
# # =========================================================================
# print("Opening OLX Lahore Motorcycles Marketplace...")
# driver.get("https://www.olx.com.pk/lahore_g4060673/motorcycles_c81")
# time.sleep(6)

# try:
#     # STEP 2: SEARCH QUERY SUBMISSION
#     print(f"Typing search query: '{query}'...")
#     search_xpath = "//input[@type='search' or @type='text' and contains(@placeholder, 'Search')] | //input[contains(@placeholder, 'Find')]"
#     safe_type_and_enter(search_xpath, query, "Search Field")
#     print("Search parameter processed. Waiting for layout data refresh...")
#     time.sleep(7)

#     # STEP 3: APPLY MINIMUM BUDGET LIMITS
#     print(f"Applying budget floor limit: {min_price_val}...")
#     min_xpath = "//input[@name='min'] | //input[contains(@placeholder, 'Min')] | //input[@data-aut-id='min-price-input']"
#     safe_type_and_enter(min_xpath, min_price_val, "Minimum Budget Field")
#     time.sleep(3)

#     # STEP 4: APPLY MAXIMUM BUDGET LIMITS
#     print(f"Applying budget ceiling limit: {max_price_val}...")
#     max_xpath = "//input[@name='max'] | //input[contains(@placeholder, 'Max')] | //input[@data-aut-id='max-price-input']"
#     safe_type_and_enter(max_xpath, max_price_val, "Maximum Budget Field")
#     print("Filters successfully synced onto active frame view.")
#     time.sleep(6)

# except Exception as e:
#     print(f"\n[CRITICAL FAULT]: Interaction steps broke -> {e}")
#     driver.quit()
#     exit()

# # =========================================================================
# # STEP 5: PAGE SCROLL BUFFER TRACKER
# # =========================================================================
# print("Scrolling to buffer full item listing profiles...")
# last_height = driver.execute_script("return document.body.scrollHeight")
# scroll_attempts = 0
# max_scroll_attempts = 10

# while scroll_attempts < max_scroll_attempts:
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(3)
#     new_height = driver.execute_script("return document.body.scrollHeight")
#     if new_height == last_height:
#         break
#     last_height = new_height
#     scroll_attempts += 1

# # =========================================================================
# # STEP 6: COMPILE CLEAN TARGET DIRECTORIES ARRAY
# # =========================================================================
# items = driver.find_elements(By.CSS_SELECTOR, "a[href*='/item/']")
# links = []
# for item in items:
#     href = item.get_attribute("href")
#     if href and href not in links:
#         links.append(href)

# print(f"\nTotal Item Profiles Found: {len(links)}")
# print("Beginning detailed item extraction data capture...\n")

# # =========================================================================
# # STEP 7: RESILIENT PRODUCT DETAIL PROCESSING ENGINE
# # =========================================================================
# scraped_results = []  
# valid_product_count = 0

# for i, product_url in enumerate(links):
#     try:
#         driver.get(product_url)
#         time.sleep(4)  # Wait for JavaScript framework data block mounts

#         # 1. PROFILE TITLE EXTRACTOR
#         title = "No Title Listed"
#         title_selectors = [
#             (By.TAG_NAME, "h1"),
#             (By.XPATH, "//div[contains(@class, '_2961c394')]//h1"),
#             (By.CSS_SELECTOR, "h1[class*='title']")
#         ]
#         for selector_type, selector_val in title_selectors:
#             try:
#                 el = driver.find_element(selector_type, selector_val)
#                 if el.text.strip():
#                     title = el.text.strip()
#                     break
#             except:
#                 continue

#         # 2. PROFILE PRICE VALUE EXTRACTOR
#         price_text = "No Price Listed"
#         price_selectors = [
#             (By.XPATH, "//span[contains(text(),'Rs')]"),
#             (By.XPATH, "//*[contains(text(),'Rs')]"),
#             (By.CSS_SELECTOR, "[class*='price']")
#         ]
#         for selector_type, selector_val in price_selectors:
#             try:
#                 el = driver.find_element(selector_type, selector_val)
#                 if "Rs" in el.text:
#                     price_text = el.text.strip()
#                     break
#             except:
#                 continue

#         # 3. PROFILE SPECIFICATION DESCRIPTION BLOCK EXTRACTOR
#         description = "No Specification Data Provided"
#         description_selectors = [
#             (By.XPATH, "//div[contains(@class, '_2961c394') and @aria-label='Description']"),
#             (By.CLASS_NAME, "_2961c394"),
#             (By.XPATH, "//h2[contains(text(),'Description')]/following-sibling::div"),
#             (By.XPATH, "//div[@data-aut-id='itemDescription']")
#         ]
#         for selector_type, selector_val in description_selectors:
#             try:
#                 el = driver.find_element(selector_type, selector_val)
#                 if el.text.strip():
#                     description = el.text.strip()
#                     break
#             except:
#                 continue

#         # Commit target item structure variables to records list
#         if title != "No Title Listed" or price_text != "No Price Listed":
#             valid_product_count += 1
#             product_data = {
#                 "title": title,
#                 "price": price_text,
#                 "link": product_url,
#                 "description": description
#             }
#             scraped_results.append(product_data)

#             print("========================================")
#             print(f"STORED PROFILE CARD {valid_product_count} (Ref Index: {i+1} of {len(links)})")
#             print("----------------------------------------")
#             print("Title:      ", title)
#             print("Price:      ", price_text)
#             print("Link:       ", product_url)
#             print("Description:\n", description[:250] + "..." if len(description) > 250 else description)
#             print("========================================\n")

#     except Exception as e:
#         print(f"Skipping profile item layout path position {i+1}: {e}")
#         continue

# driver.quit()

# # =========================================================================
# # STEP 8: EXTERNAL FILE ARCHIVE CONTROLLER 
# # =========================================================================
# filename = "cd_70_2019.json"
# with open(filename, "w", encoding="utf-8") as json_file:
#     json.dump(scraped_results, json_file, indent=4, ensure_ascii=False)

# print(f"\nOperations finalized. Saved {valid_product_count} verified structures inside workspace text directory: '{filename}'")
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import json

# ======================
# CONFIG
# ======================
search_query = "cd 70 2019"
location_name = "Lahore"
min_price = "70000"
max_price = "150000"

# ======================
# DRIVER SETUP
# ======================
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)
wait = WebDriverWait(driver, 15)

# ======================
# STEP 1: OLX KHOLO
# ======================
driver.get("https://www.olx.com.pk")
time.sleep(4)
print("✅ OLX khul gaya")

# ======================
# STEP 2: SEARCH BAR
# ======================
search_box = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "input[autocomplete='free-text-search']"))
)
search_box.click()
search_box.clear()
search_box.send_keys(search_query)
search_box.send_keys(Keys.ENTER)
time.sleep(5)
print(f"✅ Search kiya: {search_query}")

# ======================
# STEP 3: LOCATION
# ======================
try:
    loc_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[autocomplete='location-search']"))
    )
    loc_input.click()
    time.sleep(1)
    loc_input.send_keys(Keys.CONTROL + "a")
    loc_input.send_keys(Keys.DELETE)
    time.sleep(1)
    loc_input.send_keys(location_name)
    time.sleep(2)

    lahore_option = wait.until(
        EC.element_to_be_clickable((By.XPATH,
            f"//*[@aria-label='Locations dropdown']//*[contains(text(),'{location_name}')]"
        ))
    )
    lahore_option.click()
    time.sleep(4)  # page reload hogi location ke baad
    print(f"✅ Location set: {location_name}")

except Exception as e:
    print(f"❌ Location failed: {e}")

# ======================
# STEP 4: MIN PRICE SET KARO
# Website reload hogi min set karne ke baad
# ======================
try:
    min_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input._8206e8bf.dcca86d9[placeholder='Min']"))
    )
    min_input.click()
    min_input.clear()
    min_input.send_keys(min_price)
    min_input.send_keys(Keys.ENTER)  # Enter dabaoge toh website reload hogi
    print(f"✅ Min price set: {min_price}")

    # Website reload hone ka wait karo
    time.sleep(5)
    print("✅ Page reload ho gaya min ke baad")

except Exception as e:
    print(f"❌ Min price failed: {e}")

# ======================
# STEP 5: MAX PRICE SET KARO
# Reload ke BAAD fresh element dhundo
# ======================
try:
    max_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input._8206e8bf.dcca86d9[placeholder='Max']"))
    )
    max_input.click()
    max_input.clear()
    max_input.send_keys(max_price)
    max_input.send_keys(Keys.ENTER)  # Yeh bhi reload karega
    print(f"✅ Max price set: {max_price}")

    # Max ke baad bhi reload wait karo
    time.sleep(5)
    print("✅ Page reload ho gaya max ke baad")

except Exception as e:
    print(f"❌ Max price failed: {e}")

print("\n✅ Sab filters set! Ab scraping shuru...")

# ======================
# STEP 6: SAARE LINKS COLLECT KARO (ALL PAGES)
# ======================
links = []
page_num = 1

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    items = driver.find_elements(By.CSS_SELECTOR, "a[href*='/item/']")
    new_found = 0
    for item in items:
        href = item.get_attribute("href")
        if href and href not in links:
            links.append(href)
            new_found += 1

    print(f"Page {page_num}: {new_found} naye links | Total: {len(links)}")

    try:
        next_btn = driver.find_element(By.XPATH,
            "//a[@data-aut-id='btnNextPage'] | //a[contains(@aria-label,'Next')]"
        )
        next_btn.click()
        time.sleep(4)
        page_num += 1
    except:
        print(f"✅ Last page — total {len(links)} links mile")
        break

# ======================
# STEP 7: HAR LISTING SCRAPE KARO
# ======================
data = []

for i, url in enumerate(links):
    try:
        driver.get(url)
        time.sleep(3)

        # TITLE
        title = "N/A"
        try:
            title = driver.find_element(By.CSS_SELECTOR, "h1._75bce902").text.strip()
        except:
            try:
                title = driver.find_element(By.TAG_NAME, "h1").text.strip()
            except:
                pass

        # PRICE
        price = "N/A"
        try:
            price = driver.find_element(By.XPATH, "//span[contains(text(),'Rs')]").text.strip()
        except:
            pass

        # LOCATION
        location = "Unknown"
        try:
            location = driver.find_element(
                By.CSS_SELECTOR, "span[aria-label='Location']"
            ).text.strip()
        except:
            pass

        # DESCRIPTION
        description = "N/A"
        try:
            description = driver.find_element(
                By.CSS_SELECTOR, "div[aria-label='Description']"
            ).text.replace("Description", "").strip()
        except:
            pass

        data.append({
            "no": i + 1,
            "title": title,
            "price": price,
            "location": location,
            "description": description,
            "link": url
        })

        print(f"[{i+1}/{len(links)}] {title} | {price} | {location}")
        print(f"  Desc: {description[:80]}...")

    except Exception as e:
        print(f"[{i+1}] Error: {e}")
        continue

# ======================
# STEP 8: JSON SAVE
# ======================
with open("olx_cd70_lahore.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

driver.quit()
print(f"\n✅ Done! Total {len(data)} listings saved to olx_cd70_lahore.json")