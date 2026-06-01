# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import json

# # ======================
# # CONFIG
# # ======================
# search_query = "iphone 14"

# # ======================
# # HELPER FUNCTIONS
# # ======================
# def wait_for_page_refresh(driver, old_url, timeout=10):
#     """Safely waits for Amazon's dynamic AJAX reload to completely switch the URL link"""
#     start_time = time.time()
#     while time.time() - start_time < timeout:
#         try:
#             if driver.current_url != old_url:
#                 time.sleep(3.5) # Safe structural buffer for items to populate
#                 return True
#         except:
#             pass
#         time.sleep(0.5)
#     return False

# def click_apple_brand_filter(driver, wait):
#     """
#     Explicitly targets the exact Apple Brand checkbox block.
#     If the text search or typical checkbox icon gets hidden, it extracts the direct link element.
#     """
#     print("\n--- Applying Brand Filter: Apple ---")
#     old_url = driver.current_url
#     try:
#         # A highly accurate list of alternative XPaths targeting the exact link structure containing 'Apple'
#         xpath_alternatives = [
#             "//li[@id='p_123/110955']//a",  # Amazon's backend identifier code for Apple
#             "//li[contains(@data-apb-href, 'Apple')]//a",
#             "//span[contains(@class, 'a-size-base') and text()='Apple']/ancestor::a",
#             "//a[.//span[text()='Apple']]"
#         ]
        
#         filter_el = None
#         for xpath in xpath_alternatives:
#             try:
#                 filter_el = driver.find_element(By.XPATH, xpath)
#                 if filter_el:
#                     break
#             except:
#                 continue
                
#         if not filter_el:
#             # Absolute fallback if element is not immediately rendered
#             filter_el = wait.until(EC.presence_of_element_located((By.XPATH, "//a[.//span[text()='Apple']]")))

#         # Bring it into screen focus smoothly
#         driver.execute_script("arguments[0].scrollIntoView({block:'center'});", filter_el)
#         time.sleep(1.5)
        
#         # Fire a direct native JS click to ensure the checkbox turns blue
#         driver.execute_script("arguments[0].click();", filter_el)
#         print("✅ Apple filter click executed successfully.")
        
#         wait_for_page_refresh(driver, old_url)
#         return True
#     except Exception as e:
#         print(f"❌ Failed to locate Apple Brand checkbox option: {e}")
#         return False

# def wait_for_amazon_load(driver, wait):
#     """Pura results grid load hone ka standard check lagata hai"""
#     try:
#         wait.until(EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#         ))
#     except:
#         pass

# # ======================
# # DRIVER SETUP
# # ======================
# options = webdriver.ChromeOptions()
# options.add_argument("--start-maximized")
# options.add_argument("--disable-blink-features=AutomationControlled")
# options.add_experimental_option("excludeSwitches", ["enable-automation"])
# options.add_experimental_option("useAutomationExtension", False)
# options.add_argument(
#     "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#     "AppleWebKit/537.36 (KHTML, like Gecko) "
#     "Chrome/124.0.0.0 Safari/537.36"
# )

# driver = webdriver.Chrome(
#     service=Service(ChromeDriverManager().install()),
#     options=options
# )
# wait = WebDriverWait(driver, 15)

# # ======================
# # STEP 1: OPEN AMAZON
# # ======================
# driver.get("https://www.amazon.com/")
# time.sleep(3)
# print("✅ Amazon interface loaded")

# # ======================
# # STEP 2: SEARCH QUERY
# # ======================
# search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
# search_box.click()
# search_box.clear()
# search_box.send_keys(search_query)
# search_box.send_keys(Keys.ENTER)
# time.sleep(3)

# wait_for_amazon_load(driver, wait)
# print("✅ Base product catalog rendered.")

# # ======================
# # STEP 3: APPLY BRAND FILTER
# # ======================
# click_apple_brand_filter(driver, wait)

# wait_for_amazon_load(driver, wait)
# print("✅ Page updated. Scraping Apple products now...")
# time.sleep(2)

# # ======================
# # STEP 4: DATA SCRAPING ROUTINE
# # ======================
# data = []
# page_num = 1

# while True:
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(3)

#     product_cards = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#     print(f"\nPage {page_num}: Found {len(product_cards)} products")

#     if len(product_cards) == 0:
#         break

#     for card in product_cards:
#         try:
#             # --- TITLE ---
#             title = "N/A"
#             try:
#                 title_el = card.find_element(By.CSS_SELECTOR, "h2.a-size-mini span.a-text-normal")
#                 title = title_el.text.strip()
#             except:
#                 try:
#                     title = card.find_element(By.CSS_SELECTOR, "h2 span").text.strip()
#                 except:
#                     pass

#             # --- PRICE ---
#             price = "N/A"
#             try:
#                 symbol = card.find_element(By.CSS_SELECTOR, "span.a-price-symbol").text.strip()
#                 whole = card.find_element(By.CSS_SELECTOR, "span.a-price-whole").text.strip().rstrip(".")
#                 fraction = "00"
#                 try:
#                     fraction = card.find_element(By.CSS_SELECTOR, "span.a-price-fraction").text.strip()
#                 except:
#                     pass
#                 price = f"{symbol}{whole}.{fraction}"
#             except:
#                 try:
#                     price = card.find_element(By.CSS_SELECTOR, "span.a-offscreen").text.strip()
#                 except:
#                     pass

#             # --- LINK ---
#             link = "N/A"
#             try:
#                 href = card.find_element(By.CSS_SELECTOR, "h2 a.a-link-normal").get_attribute("href")
#                 link = "https://www.amazon.com" + href if href.startswith("/") else href
#             except:
#                 pass

#             if title and title != "N/A":
#                 entry = {
#                     "no": len(data) + 1,
#                     "title": title,
#                     "price": price,
#                     "link": link
#                 }
#                 data.append(entry)
#                 print(f"  [{len(data)}] {title[:60]}... -> Price: {price}")

#         except Exception as e:
#             continue

#     # --- NEXT PAGE NAVIGATION ---
#     try:
#         next_btn = driver.find_element(
#             By.CSS_SELECTOR,
#             "a.s-pagination-item.s-pagination-next:not(.s-pagination-disabled)"
#         )
#         driver.execute_script("arguments[0].scrollIntoView({block:'center'});", next_btn)
#         time.sleep(1.5)
        
#         old_url = driver.current_url
#         driver.execute_script("arguments[0].click();", next_btn)
#         page_num += 1
#         print(f"\n➡️ Moving to Page {page_num}...")
#         wait_for_page_refresh(driver, old_url)
#     except:
#         print(f"\n✅ All pages successfully processed. Total items collected: {len(data)}.")
#         break

# # ======================
# # STEP 5: JSON SAVE
# # ======================
# output_file = "amazon_iphone14_apple_brand.json"
# with open(output_file, "w", encoding="utf-8") as f:
#     json.dump(data, f, indent=4, ensure_ascii=False)

# driver.quit()
# print(f"\nFinished! Output saved to: {output_file}")
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import json

# # ======================
# # CONFIG
# # ======================
# SEARCH_QUERY = "iphone"
# MAX_PAGES = 3          # How many result pages to collect links from
# OUTPUT_FILE = "amazon_iphone_filtered.json"

# # ======================
# # DRIVER SETUP
# # ======================
# def create_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option("useAutomationExtension", False)
#     options.add_argument(
#         "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#         "AppleWebKit/537.36 (KHTML, like Gecko) "
#         "Chrome/124.0.0.0 Safari/537.36"
#     )
#     driver = webdriver.Chrome(
#         service=Service(ChromeDriverManager().install()),
#         options=options
#     )
#     return driver


# # ======================
# # WAIT HELPERS
# # ======================
# def wait_for_results(driver, wait, timeout=15):
#     """Wait until product grid is visible on screen"""
#     try:
#         wait.until(EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#         ))
#         time.sleep(2)  # Extra buffer for full render
#         print("  ✅ Results grid loaded.")
#     except Exception as e:
#         print(f"  ⚠️ Results grid wait timed out: {e}")


# def wait_for_dom_stable(driver, seconds=3):
#     """Static sleep to allow DOM to fully settle after filter click"""
#     time.sleep(seconds)


# # ======================
# # FILTER FUNCTIONS
# # ======================

# def apply_filter_by_text(driver, wait, filter_text, section_hint=""):
#     """
#     Generic filter applier — finds a sidebar link whose visible span text
#     exactly or partially matches `filter_text`.
#     Returns True on success, False on failure.
#     """
#     print(f"\n  🔍 Applying filter: '{filter_text}' (section: {section_hint or 'any'})")

#     # Multiple XPath strategies from specific to broad
#     xpaths = [
#         f"//span[@class='a-size-base a-color-base' and normalize-space(text())='{filter_text}']/ancestor::a[1]",
#         f"//span[normalize-space(text())='{filter_text}']/ancestor::a[1]",
#         f"//a[.//span[normalize-space(text())='{filter_text}']]",
#         f"//a[contains(normalize-space(.), '{filter_text}') and not(contains(@class,'s-pagination'))]",
#     ]

#     filter_el = None
#     for xpath in xpaths:
#         try:
#             elements = driver.find_elements(By.XPATH, xpath)
#             # Prefer elements inside a sidebar/filter panel
#             for el in elements:
#                 # Skip navigation, breadcrumb, or result links
#                 tag_classes = el.get_attribute("class") or ""
#                 href = el.get_attribute("href") or ""
#                 if "s-pagination" in tag_classes:
#                     continue
#                 if "/s?" in href or "k=" in href or "rh=" in href:
#                     # Amazon filter links contain 'rh=' parameter
#                     filter_el = el
#                     break
#             if filter_el:
#                 break
#         except Exception:
#             continue

#     # Fallback: just pick first match with the text
#     if not filter_el:
#         for xpath in xpaths:
#             try:
#                 filter_el = driver.find_element(By.XPATH, xpath)
#                 if filter_el:
#                     break
#             except Exception:
#                 continue

#     if not filter_el:
#         print(f"  ❌ Filter '{filter_text}' not found in sidebar.")
#         return False

#     try:
#         driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", filter_el)
#         time.sleep(1.5)
#         driver.execute_script("arguments[0].click();", filter_el)
#         print(f"  ✅ Clicked filter: '{filter_text}'")

#         # Wait for page to reload/update — check for spinner disappearance
#         wait_for_dom_stable(driver, 4)
#         wait_for_results(driver, wait)
#         return True
#     except Exception as e:
#         print(f"  ❌ Could not click filter '{filter_text}': {e}")
#         return False


# def expand_see_more_if_needed(driver, section_keyword):
#     """Click 'See more' inside a filter section if it exists"""
#     try:
#         see_more_xpath = (
#             f"//div[contains(@id,'{section_keyword}') or contains(@cel_widget_id,'{section_keyword}')]"
#             f"//a[.//span[contains(text(),'See more') or contains(text(),'see more')]]"
#         )
#         btn = driver.find_element(By.XPATH, see_more_xpath)
#         driver.execute_script("arguments[0].click();", btn)
#         time.sleep(1.5)
#         print(f"  📂 'See more' expanded in section: {section_keyword}")
#     except Exception:
#         pass  # Silently skip if not found


# # ======================
# # COLLECT PRODUCT LINKS FROM LISTING PAGES
# # ======================
# def collect_product_links(driver, wait, max_pages=3):
#     """Scroll through paginated results and collect all product detail URLs"""
#     all_links = []
#     page = 1

#     while page <= max_pages:
#         print(f"\n📄 Scraping page {page} for product links...")

#         # Scroll to load lazy images/cards
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2);")
#         time.sleep(1.5)
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         time.sleep(2)

#         cards = driver.find_elements(
#             By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
#         )
#         print(f"  Found {len(cards)} product cards on this page.")

#         # DEBUG: print first card's outer HTML to diagnose selector issues
#         if cards:
#             try:
#                 sample = cards[0].get_attribute("outerHTML")[:1000]
#                 print(f"\n  🧪 DEBUG first card HTML:\n{sample}\n")
#             except Exception:
#                 pass

#         for card in cards:
#             href = None

#             # Strategy 1: any <a> inside <h2> (most reliable)
#             try:
#                 anchor = card.find_element(By.CSS_SELECTOR, "h2 a")
#                 href = anchor.get_attribute("href")
#             except Exception:
#                 pass

#             # Strategy 2: data-asin attribute on the card + build URL
#             if not href:
#                 try:
#                     asin = card.get_attribute("data-asin")
#                     if asin:
#                         href = f"https://www.amazon.com/dp/{asin}"
#                 except Exception:
#                     pass

#             # Strategy 3: any anchor with /dp/ in href inside the card
#             if not href:
#                 try:
#                     anchors = card.find_elements(By.CSS_SELECTOR, "a[href*='/dp/']")
#                     if anchors:
#                         href = anchors[0].get_attribute("href")
#                 except Exception:
#                     pass

#             # Strategy 4: any a.a-link-normal inside card
#             if not href:
#                 try:
#                     anchor = card.find_element(By.CSS_SELECTOR, "a.a-link-normal[href*='/dp/']")
#                     href = anchor.get_attribute("href")
#                 except Exception:
#                     pass

#             if href:
#                 # Keep only up to and including the ASIN — strip ref/query params
#                 # Amazon product URLs look like: /dp/ASIN/ref=... or /Product-Name/dp/ASIN/...
#                 if "/dp/" in href:
#                     base = href.split("/dp/")[0]
#                     asin_part = href.split("/dp/")[1].split("/")[0].split("?")[0]
#                     clean_href = f"https://www.amazon.com/dp/{asin_part}"
#                 else:
#                     clean_href = href.split("?")[0]

#                 if clean_href not in all_links and "/dp/" in clean_href:
#                     all_links.append(clean_href)
#                     print(f"    🔗 Found: {clean_href}")
#             else:
#                 print(f"    ⚠️ Could not extract link from card")

#         # Try clicking Next page
#         try:
#             next_btn = driver.find_element(
#                 By.CSS_SELECTOR,
#                 "a.s-pagination-next:not(.s-pagination-disabled)"
#             )
#             print(f"  ➡️ Going to page {page + 1}...")
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", next_btn)
#             time.sleep(1)
#             driver.execute_script("arguments[0].click();", next_btn)
#             time.sleep(5)
#             wait_for_results(driver, wait)
#             page += 1
#         except Exception:
#             print(f"  🏁 No more pages found. Total links collected: {len(all_links)}")
#             break

#     return all_links


# # ======================
# # DEEP SCRAPE EACH PRODUCT PAGE
# # ======================
# def scrape_product_detail(driver, url, index):
#     """Visit a single product page and extract structured data"""
#     try:
#         driver.get(url)
#         time.sleep(3.5)

#         # --- TITLE ---
#         title = "N/A"
#         for sel in ["#productTitle", "h1.a-spacing-none span", "h1 span#title"]:
#             try:
#                 title = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                 if title:
#                     break
#             except Exception:
#                 continue

#         # --- PRICE ---
#         price = "N/A"
#         price_selectors = [
#             "span.a-price span.a-offscreen",
#             "#price_inside_buybox",
#             "#priceblock_ourprice",
#             "#priceblock_dealprice",
#             ".a-price .a-offscreen",
#             "#corePrice_feature_div span.a-offscreen",
#         ]
#         for sel in price_selectors:
#             try:
#                 val = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("innerHTML").strip()
#                 if val:
#                     price = val
#                     break
#             except Exception:
#                 continue

#         # --- AVAILABILITY ---
#         stock = "N/A"
#         try:
#             avail_text = driver.find_element(By.ID, "availability").text.strip().lower()
#             stock = "Out of Stock" if "out of stock" in avail_text else "In Stock"
#         except Exception:
#             pass

#         # --- RATING ---
#         rating = "N/A"
#         try:
#             rating = driver.find_element(
#                 By.CSS_SELECTOR, "span[data-hook='rating-out-of-text']"
#             ).text.strip()
#         except Exception:
#             try:
#                 rating = driver.find_element(
#                     By.CSS_SELECTOR, "#acrPopover span.a-icon-alt"
#                 ).get_attribute("innerHTML").strip()
#             except Exception:
#                 pass

#         # --- REVIEW COUNT ---
#         reviews = "N/A"
#         try:
#             reviews = driver.find_element(
#                 By.ID, "acrCustomerReviewText"
#             ).text.strip()
#         except Exception:
#             pass

#         result = {
#             "no": index + 1,
#             "title": title,
#             "price": price,
#             "stock": stock,
#             "rating": rating,
#             "reviews": reviews,
#             "link": url,
#         }

#         print(f"  ✅ [{index+1}] {title[:55]}... | {price} | {stock}")
#         return result

#     except Exception as e:
#         print(f"  ❌ [{index+1}] Failed to scrape {url[:60]}: {e}")
#         return {"no": index + 1, "title": "ERROR", "price": "N/A", "stock": "N/A",
#                 "rating": "N/A", "reviews": "N/A", "link": url}


# # ======================
# # MAIN EXECUTION
# # ======================
# def main():
#     driver = create_driver()
#     wait = WebDriverWait(driver, 20)

#     # ---- STEP 1: Open Amazon & Search ----
#     print("\n🌐 Opening Amazon...")
#     driver.get("https://www.amazon.com/")
#     time.sleep(3)

#     print(f"🔎 Searching for: '{SEARCH_QUERY}'")
#     search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
#     search_box.clear()
#     search_box.send_keys(SEARCH_QUERY)
#     search_box.send_keys(Keys.ENTER)
#     time.sleep(4)
#     wait_for_results(driver, wait)

#     # ---- STEP 2: Apply Filters ----
#     print("\n🎛️ === APPLYING FILTERS ===")

#     # Filter 1: Brand = Apple
#     apply_filter_by_text(driver, wait, "Apple", "brand")

#     # Filter 2: Storage = 512 GB
#     # Try expanding 'See more' in storage section first
#     expand_see_more_if_needed(driver, "feature_twenty-nine")
#     expand_see_more_if_needed(driver, "storage")
#     apply_filter_by_text(driver, wait, "512 GB", "storage")

#     # Filter 3: Model Year = 2024
#     expand_see_more_if_needed(driver, "date_first_available")
#     expand_see_more_if_needed(driver, "model_year")
#     # Try both "2024" and "2024 & Newer" variants Amazon shows
#     success = apply_filter_by_text(driver, wait, "2024", "year")
#     if not success:
#         apply_filter_by_text(driver, wait, "2024 & Newer", "year")

#     print("\n📋 Filters applied. Checking result count...")
#     time.sleep(3)

#     cards_check = driver.find_elements(
#         By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
#     )
#     print(f"✅ Products visible after filters: {len(cards_check)}")

#     if len(cards_check) == 0:
#         print("\n⚠️ No products found with all 3 filters. Trying with only Apple + 512GB...")
#         # Driver is already on the page — refresh and redo with 2 filters only
#         driver.get("https://www.amazon.com/")
#         time.sleep(2)
#         search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
#         search_box.clear()
#         search_box.send_keys(SEARCH_QUERY)
#         search_box.send_keys(Keys.ENTER)
#         time.sleep(4)
#         wait_for_results(driver, wait)

#         apply_filter_by_text(driver, wait, "Apple", "brand")
#         expand_see_more_if_needed(driver, "feature_twenty-nine")
#         apply_filter_by_text(driver, wait, "512 GB", "storage")

#         cards_check = driver.find_elements(
#             By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
#         )
#         print(f"✅ Products visible after fallback filters: {len(cards_check)}")

#     # ---- STEP 3: Collect all product links ----
#     print("\n🔗 Collecting product links from result pages...")
#     product_links = collect_product_links(driver, wait, max_pages=MAX_PAGES)
#     print(f"\n📦 Total unique product links to scrape: {len(product_links)}")

#     if not product_links:
#         print("❌ No links found. Exiting.")
#         driver.quit()
#         return

#     # ---- STEP 4: Deep scrape each product ----
#     print("\n🕷️ === DEEP SCRAPING PRODUCT PAGES ===")
#     all_products = []
#     for i, url in enumerate(product_links):
#         print(f"\n🔄 [{i+1}/{len(product_links)}] {url[:70]}")
#         product = scrape_product_detail(driver, url, i)
#         all_products.append(product)
#         time.sleep(1.5)  # Polite delay between requests

#     # ---- STEP 5: Save output ----
#     with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
#         json.dump(all_products, f, indent=4, ensure_ascii=False)

#     driver.quit()
#     print(f"\n🎉 Done! {len(all_products)} products saved to: {OUTPUT_FILE}")


# if __name__ == "__main__":
#     main()



# give all filter to user and then user seklect the filter and scrap 
# desire product
# Amazon Product Scraper — Dynamic Filters
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# import json

# # ======================
# # CONFIG
# # ======================
# OUTPUT_FILE = "amazon_scraped_results.json"

# PRICE_RANGE_MAP = {
#     "Under $100":   "p_36:0-10000",
#     "$100 - $200":  "p_36:10000-20000",
#     "$200 - $500":  "p_36:20000-50000",
#     "$500 - $1000": "p_36:50000-100000",
#     "Over $1000":   "p_36:100000-",
# }


# # ======================
# # DRIVER SETUP
# # ======================
# def create_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option("useAutomationExtension", False)
#     options.add_argument(
#         "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#         "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
#     )
#     return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# # ======================
# # WAIT HELPERS
# # ======================
# def wait_for_results(driver, wait):
#     try:
#         wait.until(EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#         ))
#         time.sleep(2)
#         print("  ✅ Results grid loaded.")
#     except Exception as e:
#         print(f"  ⚠️  Results grid timed out: {e}")


# def expand_all_see_more(driver):
#     """Click every 'See more' in sidebar to reveal hidden filter options."""
#     try:
#         btns = driver.find_elements(
#             By.開PATH,
#             "//div[@id='s-refinements']//a[.//span[contains(text(),'See more')]]"
#             " | //span[text()='See more']/parent::a"
#         )
#         count = 0
#         for btn in btns:
#             try:
#                 driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
#                 driver.execute_script("arguments[0].click();", btn)
#                 time.sleep(0.8)
#                 count += 1
#             except Exception:
#                 pass
#         if count:
#             print(f"  📂 Expanded {count} 'See more' section(s).")
#     except Exception:
#         pass
#     time.sleep(1)


# # ======================
# # SCRAPE FILTERS (FLATTENED APPROACH)
# # ======================
# def load_filters(driver):
#     """Reads Amazon's left sidebar and returns a flat list of dicts with IDs."""
#     filters = []
#     counter = 1

#     try:
#         groups = driver.find_elements(
#             By.XPATH,
#             "//div[@id='s-refinements']//div[@role='group']"
#         )

#         for group in groups:
#             try:
#                 title = group.get_attribute("aria-labelledby")
#                 if title:
#                     title = driver.find_element(By.ID, title).text.strip()
#                 else:
#                     title = "Unknown"
#             except Exception:
#                 title = "Unknown"

#             options = group.find_elements(By.XPATH, ".//a | .//input/parent::*")

#             for option in options:
#                 # Splitting on newline captures clean text if counts/ratings nest below
#                 text = option.text.strip().split("\n")[0].strip()

#                 if not text:
#                     continue

#                 filters.append({
#                     "id": counter,
#                     "section": title,
#                     "label": text
#                 })
#                 counter += 1

#         return filters

#     except Exception as e:
#         print(f"  ⚠️ Error loading filters: {e}")
#         return []


# # ======================
# # INTERACTIVE FILTER SELECTION
# # ======================
# def select_filters_interactively(driver):
#     """Displays all filters globally by ID and lets the user multi-select."""
#     print("\n  ⏳ Reading filters from Amazon sidebar...")
#     expand_all_see_more(driver)
    
#     all_filters = load_filters(driver)

#     if not all_filters:
#         print("  ⚠️  No filters found in sidebar using group selectors.")
#         return []

#     print("\n" + "═" * 62)
#     print("   🎛️   AVAILABLE FILTERS")
#     print("═" * 62)

#     for item in all_filters:
#         print(f"  [{item['id']:>3}]  {item['section']} ➔ {item['label']}")

#     print(f"\n  [  0]  ✅  Done — start scraping")
#     print("═" * 62)
#     print("  Enter numbers separated by commas (e.g. 1, 4, 12)")
#     print("  Press ENTER or 0 when finished")

#     selected_filters = []
#     while True:
#         raw = input("\n  Your selections ▶  ").strip()
#         if not raw or raw == "0":
#             break

#         try:
#             indices = [int(x.strip()) for x in raw.split(",")]
#             out_of_range = [i for i in indices if not (1 <= i <= len(all_filters))]
            
#             if out_of_range:
#                 print(f"  ❌  Out of range: {out_of_range}. Valid options are 1–{len(all_filters)}")
#                 continue

#             for idx in indices:
#                 match = all_filters[idx - 1]
#                 entry = {"section": match["section"], "label": match["label"]}
                
#                 if entry not in selected_filters:
#                     selected_filters.append(entry)
#                     print(f"  ✅ Added: [{match['section']}] ➔ {match['label']}")
#                 else:
#                     print(f"  ⚠️  Already selected: {match['label']}")
#             break

#         except ValueError:
#             print("  ❌  Numbers only, separated by commas.")

#     if selected_filters:
#         print("\n  📋 Final selected filters to apply:")
#         for f in selected_filters:
#             print(f"       • {f['section']:25s} ➔ {f['label']}")
            
#     return selected_filters


# # ======================
# # APPLY FILTER
# # ======================
# def apply_filter_on_page(driver, wait, section, label):
#     print(f"\n  🔧 Applying: [{section}] → {label}")

#     # Price Range Override via URL
#     if section == "Price Range" and label in PRICE_RANGE_MAP:
#         try:
#             param = PRICE_RANGE_MAP[label]
#             cur = driver.current_url
#             new_url = (cur + "%2C" + param) if "rh=" in cur else (cur + "&rh=" + param)
#             driver.get(new_url)
#             time.sleep(4)
#             wait_for_results(driver, wait)
#             print(f"  ✅ Price filter applied: {label}")
#             return True
#         except Exception as e:
#             print(f"  ❌ Price filter failed: {e}")
#             return False

#     # Check if already active
#     already_active_xpaths = [
#         f"//div[@id='s-refinements']//span[contains(@class,'a-text-bold') and normalize-space(text())='{label}']",
#         f"//div[@id='s-refinements']//i[contains(@class,'a-icon-checkbox-selected')]/ancestor::a[.//span[contains(text(),'{label}')]]",
#         f"//div[@id='s-refinements']//span[@aria-checked='true' and contains(text(),'{label}')]",
#     ]
#     for xpath in already_active_xpaths:
#         try:
#             el = driver.find_element(By.XPATH, xpath)
#             if el:
#                 print(f"  ✅ '{label}' already selected. Skipping.")
#                 return True
#         except Exception:
#             pass

#     # Text / Checkbox filter
#     text_xpaths = [
#         f"//div[@id='s-refinements']//a[contains(@href,'rh=') and .//span[normalize-space(text())='{label}']]",
#         f"//div[@id='s-refinements']//a[contains(@href,'rh=') and .//span[contains(text(),'{label}')]]",
#         f"//div[@id='s-refinements']//span[normalize-space(text())='{label}']/ancestor::a[1]",
#     ]
#     for xpath in text_xpaths:
#         try:
#             els = driver.find_elements(By.XPATH, xpath)
#             for el in els:
#                 inner_text = el.text.strip()
#                 if not inner_text:
#                     continue
#                 driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
#                 time.sleep(1.2)
#                 driver.execute_script("arguments[0].click();", el)
#                 print(f"  ✅ Clicked: {label}")
#                 time.sleep(4)
#                 wait_for_results(driver, wait)
#                 return True
#         except Exception:
#             continue

#     # Swatch (color) filter
#     swatch_xpaths = [
#         f"//div[@id='s-refinements']//a[.//img[contains(@alt,'{label}') or contains(@aria-label,'{label}')]]",
#         f"//div[@id='s-refinements']//a[contains(@title,'{label}')]",
#         f"//div[@id='s-refinements']//img[contains(@alt,'{label}')]/parent::a",
#     ]
#     for xpath in swatch_xpaths:
#         try:
#             el = driver.find_element(By.XPATH, xpath)
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
#             time.sleep(1.2)
#             driver.execute_script("arguments[0].click();", el)
#             print(f"  ✅ Clicked swatch: {label}")
#             time.sleep(4)
#             wait_for_results(driver, wait)
#             return True
#         except Exception:
#             continue

#     print(f"  ⚠️  '{label}' not found in sidebar.")
#     return False


# # ======================
# # COLLECT PRODUCT LINKS
# # ======================
# def collect_product_links(driver, wait, max_pages):
#     all_links = []
#     page = 1

#     while page <= max_pages:
#         print(f"\n📄 Page {page}/{max_pages} — collecting links...")

#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
#         time.sleep(1.5)
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         time.sleep(2)

#         cards = driver.find_elements(
#             By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
#         )
#         print(f"  Cards found: {len(cards)}")

#         for card in cards:
#             href = None
#             try:
#                 href = card.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
#             except Exception:
#                 pass
#             if not href:
#                 try:
#                     asin = card.get_attribute("data-asin")
#                     if asin:
#                         href = f"https://www.amazon.com/dp/{asin}"
#                 except Exception:
#                     pass
#             if not href:
#                 try:
#                     anchors = card.find_elements(By.CSS_SELECTOR, "a[href*='/dp/']")
#                     if anchors:
#                         href = anchors[0].get_attribute("href")
#                 except Exception:
#                     pass

#             if href and "/dp/" in href:
#                 asin_part = href.split("/dp/")[1].split("/")[0].split("?")[0]
#                 clean = f"https://www.amazon.com/dp/{asin_part}"
#                 if clean not in all_links:
#                     all_links.append(clean)
#                     print(f"    🔗 {clean}")

#         # Pagination next
#         try:
#             nxt = driver.find_element(
#                 By.CSS_SELECTOR, "a.s-pagination-next:not(.s-pagination-disabled)"
#             )
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", nxt)
#             time.sleep(1)
#             driver.execute_script("arguments[0].click();", nxt)
#             time.sleep(5)
#             wait_for_results(driver, wait)
#             page += 1
#         except Exception:
#             print(f"  🏁 No more pages. Total links: {len(all_links)}")
#             break

#     return all_links


# # ======================
# # DEEP SCRAPE PRODUCT PAGE
# # ======================
# def scrape_product_detail(driver, url, index):
#     try:
#         driver.get(url)
#         time.sleep(3.5)

#         title = "N/A"
#         for sel in ["#productTitle", "h1 span#title", "h1.a-spacing-none span"]:
#             try:
#                 t = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                 if t:
#                     title = t
#                     break
#             except Exception:
#                 pass

#         price = "N/A"
#         for sel in [
#             "span.a-price span.a-offscreen",
#             "#price_inside_buybox",
#             "#priceblock_ourprice",
#             "#priceblock_dealprice",
#             "#corePrice_feature_div span.a-offscreen",
#         ]:
#             try:
#                 v = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("innerHTML").strip()
#                 if v:
#                     price = v
#                     break
#             except Exception:
#                 pass

#         stock = "N/A"
#         try:
#             avail = driver.find_element(By.ID, "availability").text.strip().lower()
#             stock = "Out of Stock" if "out of stock" in avail else "In Stock"
#         except Exception:
#             pass

#         rating = "N/A"
#         try:
#             rating = driver.find_element(
#                 By.CSS_SELECTOR, "span[data-hook='rating-out-of-text']"
#             ).text.strip()
#         except Exception:
#             try:
#                 rating = driver.find_element(
#                     By.CSS_SELECTOR, "#acrPopover span.a-icon-alt"
#                 ).get_attribute("innerHTML").strip()
#             except Exception:
#                 pass

#         reviews = "N/A"
#         try:
#             reviews = driver.find_element(By.ID, "acrCustomerReviewText").text.strip()
#         except Exception:
#             pass

#         result = {
#             "no":      index + 1,
#             "title":   title,
#             "price":   price,
#             "stock":   stock,
#             "rating":  rating,
#             "reviews": reviews,
#             "link":    url,
#         }
#         print(f"  ✅ [{index+1}] {title[:55]}... | {price} | {stock}")
#         return result

#     except Exception as e:
#         print(f"  ❌ [{index+1}] Failed: {e}")
#         return {"no": index+1, "title": "ERROR", "price": "N/A",
#                 "stock": "N/A", "rating": "N/A", "reviews": "N/A", "link": url}


# # ======================
# # MAIN PIPELINE
# # ======================
# def main():
#     print("\n" + "═" * 62)
#     print("   🛒   AMAZON PRODUCT SCRAPER  —  Dynamic Filters")
#     print("═" * 62)

#     # Step 1: Input Setup
#     while True:
#         query = input("\n  Enter product to search on Amazon: ").strip()
#         if query:
#             break
#         print("  ❌  Search query cannot be empty.")

#     while True:
#         pages_raw = input("  How many pages to scrape? (default 3): ").strip()
#         if not pages_raw:
#             max_pages = 3
#             break
#         if pages_raw.isdigit() and int(pages_raw) >= 1:
#             max_pages = int(pages_raw)
#             break
#         print("  ❌  Please enter a positive number.")

#     # Step 2: Browser Target Launch
#     print("\n" + "═" * 62)
#     print(f"  🚀  Launching browser and searching Amazon...")
#     print("═" * 62)

#     driver = create_driver()
#     wait   = WebDriverWait(driver, 20)

#     driver.get("https://www.amazon.com/")
#     time.sleep(3)

#     print(f"🔎 Searching: '{query}'")
#     box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
#     box.clear()
#     box.send_keys(query)
#     box.send_keys(Keys.ENTER)
#     time.sleep(4)
#     wait_for_results(driver, wait)

#     # Step 3: Run Interactive Menu Selection
#     selected_filters = select_filters_interactively(driver)

#     # Step 4: Iteratively Apply Chosen Filters
#     if selected_filters:
#         print(f"\n🎛️  Applying {len(selected_filters)} filter(s)...")
#         for f in selected_filters:
#             apply_filter_on_page(driver, wait, f["section"], f["label"])
#             expand_all_see_more(driver)
#     else:
#         print("\n⏭️  No filters applied.")

#     time.sleep(2)
#     cards_check = driver.find_elements(
#         By.CSS_SELECTOR, "div[data-component-type='s-search-result']"
#     )
#     print(f"\n✅ Products visible after filters: {len(cards_check)}")

#     # Step 5: Process Listing Links
#     print("\n🔗 Collecting product links...")
#     links = collect_product_links(driver, wait, max_pages)
#     print(f"\n📦 Total products to scrape: {len(links)}")

#     if not links:
#         print("❌ No links found. Exiting.")
#         driver.quit()
#         return

#     # Step 6: Deep Scrape Details Pages
#     print("\n🕷️  Scraping product pages...")
#     all_products = []
#     for i, url in enumerate(links):
#         print(f"\n🔄 [{i+1}/{len(links)}] {url}")
#         all_products.append(scrape_product_detail(driver, url, i))
#         time.sleep(1.5)

#     # Step 7: Serialize JSON State
#     with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
#         json.dump(all_products, f, indent=4, ensure_ascii=False)

#     driver.quit()
#     print(f"\n🎉 Done! {len(all_products)} products saved → {OUTPUT_FILE}")


# if __name__ == "__main__":
#     main()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import urllib.parse
# import time
# import json

# # ======================
# # CONFIG
# # ======================
# OUTPUT_FILE = "amazon_scraped_results.json"

# PRICE_RANGE_MAP = {
#     "Under $100":   "p_36:0-10000",
#     "$100 - $200":  "p_36:10000-20000",
#     "$200 - $500":  "p_36:20000-50000",
#     "$500 - $1000": "p_36:50000-100000",
#     "Over $1000":   "p_36:100000-",
# }


# # ======================
# # DRIVER SETUP
# # ======================
# def create_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option("useAutomationExtension", False)
#     options.add_argument(
#         "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#         "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
#     )
#     return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# # ======================
# # WAIT HELPERS
# # ======================
# def wait_for_results(driver, wait):
#     try:
#         wait.until(EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "div[data-component-type='s-search-result'], #s-refinements")
#         ))
#         time.sleep(3)
#         print("  ✅ Results and sidebar settled.")
#     except Exception as e:
#         print(f"  ⚠️  Results grid timed out: {e}")


# def expand_all_see_more(driver):
#     try:
#         btns = driver.find_elements(
#             By.XPATH,
#             "//div[@id='s-refinements']//a[.//span[contains(text(),'See more')]]"
#             " | //span[text()='See more']/parent::a"
#         )
#         count = 0
#         for btn in btns:
#             try:
#                 driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
#                 time.sleep(0.1)
#                 driver.execute_script("arguments[0].click();", btn)
#                 time.sleep(0.3)
#                 count += 1
#             except Exception:
#                 pass
#         if count:
#             print(f"  📂 Expanded {count} hidden 'See more' section(s).")
#     except Exception:
#         pass


# # ======================
# # SCRAPE FILTERS (HIERARCHICAL STRUCTURE)
# # ======================
# def load_hierarchical_filters(driver):
#     structured_filters = {}
#     try:
#         # Map out text parameters along with underlying Amazon internal query data field strings
#         groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[@role='group']")
#         if not groups:
#             groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[contains(@class, 'a-section')]")

#         for group in groups:
#             try:
#                 title = group.get_attribute("aria-labelledby")
#                 if title:
#                     title = driver.find_element(By.ID, title).text.strip()
#                 else:
#                     title = group.find_element(By.XPATH, ".//span[contains(@class, 'a-text-bold')]").text.strip()
#             except Exception:
#                 try:
#                     title = group.find_element(By.TAG_NAME, "h2").text.strip()
#                 except Exception:
#                     continue

#             if not title or title == "Unknown":
#                 continue

#             options = group.find_elements(By.XPATH, ".//li[contains(@id, 'p_')]//a | .//a[contains(@href, 'rh=')]")
#             if not options:
#                 options = group.find_elements(By.XPATH, ".//a")

#             cleaned_options = []
#             for option in options:
#                 text = option.text.strip().split("\n")[0].strip()
#                 href = option.get_attribute("href")
                
#                 if text and "See more" not in text and "See less" not in text and href:
#                     # Extract the exact internal Amazon parameter ID from the hyperlink anchor (e.g., p_89:Lacoste)
#                     parsed_url = urllib.parse.urlparse(href)
#                     queries = urllib.parse.parse_qs(parsed_url.query)
#                     rh_param = queries.get('rh', [''])[0]
                    
#                     param_value = None
#                     if "p_" in rh_param:
#                         parts = rh_param.split(",")
#                         for part in parts:
#                             if "p_" in part:
#                                 param_value = part
                    
#                     if text not in [o['label'] for o in cleaned_options]:
#                         cleaned_options.append({"label": text, "param": param_value})

#             if cleaned_options:
#                 if title in structured_filters:
#                     structured_filters[title].extend(cleaned_options)
#                 else:
#                     structured_filters[title] = cleaned_options

#         return structured_filters
#     except Exception as e:
#         print(f"  ⚠️ Error parsing sidebar elements: {e}")
#         return {}


# # ======================
# # INTERACTIVE SELECTION
# # ======================
# def select_filters_interactively(driver):
#     print("\n  ⏳ Mapping Amazon sidebar options (loading ONCE from website)...")
#     expand_all_see_more(driver)
#     structured_filters = load_hierarchical_filters(driver)

#     selected_filters = []
#     if not structured_filters:
#         print("  ⚠️ No filters extracted. Continuing straight to link extraction.")
#         return selected_filters

#     categories = list(structured_filters.keys())

#     while True:
#         print("\n" + "═" * 62)
#         print("   🎛️   FILTER CATEGORIES (Cached State)")
#         print("═" * 62)
#         for i, cat in enumerate(categories, 1):
#             print(f"  [{i:>3}]  {cat} ({len(structured_filters[cat])} options)")
#         print(f"\n  [  0]  🚀 Done selecting — Apply Filters All At Once")
#         print("═" * 62)

#         while True:
#             cat_choice = input("\n  Select a category number ▶ ").strip()
#             if cat_choice == "0":
#                 return selected_filters
#             if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
#                 chosen_category = categories[int(cat_choice) - 1]
#                 break
#             print(f"  ❌ Invalid entry. Pick 0 or a valid index.")

#         sub_options = structured_filters[chosen_category]
        
#         print("\n" + "═" * 62)
#         print(f"   📂  OPTIONS FOR: {chosen_category.upper()}")
#         print("═" * 62)
#         for i, option_dict in enumerate(sub_options, 1):
#             option = option_dict["label"]
#             already_picked = any(f["section"] == chosen_category and f["label"] == option for f in selected_filters)
#             marker = "  ✔ (selected)" if already_picked else ""
#             print(f"  [{i:>3}]  {option}{marker}")
#         print("═" * 62)
#         print("  Enter index numbers separated by commas (e.g., 1, 3) or Enter to go back")

#         while True:
#             sub_choice = input("\n  Your selection ▶ ").strip()
#             if not sub_choice:
#                 break 

#             try:
#                 indices = [int(x.strip()) for x in sub_choice.split(",")]
#                 out_of_bounds = [i for i in indices if not (1 <= i <= len(sub_options))]
#                 if out_of_bounds:
#                     print(f"  ❌ Selection out of bounds.")
#                     continue

#                 for idx in indices:
#                     target_data = sub_options[idx - 1]
#                     entry = {
#                         "section": chosen_category, 
#                         "label": target_data["label"], 
#                         "param": target_data["param"]
#                     }
#                     if entry not in selected_filters:
#                         selected_filters.append(entry)
#                         print(f"  ✅ Staged: [{chosen_category}] ➔ {target_data['label']}")
#                 break
#             except ValueError:
#                 print("  ❌ Numbers only.")


# # ======================
# # BULLETPROOF URL INJECTION FILTER APPLICATION
# # ======================
# def apply_all_filters_via_url(driver, wait, selected_filters):
#     """
#     Combines all user configurations and injects them directly into the current browser URL.
#     This bypasses UI changes and side-steps element missing exceptions entirely.
#     """
#     print(f"\n⚡ Processing URL modification with {len(selected_filters)} combined filters...")
#     current_url = driver.current_url
#     parsed_url = urllib.parse.urlparse(current_url)
#     queries = urllib.parse.parse_qs(parsed_url.query)
    
#     # Extract existing parameters or set defaults
#     rh_list = []
#     existing_rh = queries.get('rh', [''])[0]
#     if existing_rh:
#         rh_list.append(existing_rh)

#     for f in selected_filters:
#         if f["section"] == "Price Range" and f["label"] in PRICE_RANGE_MAP:
#             rh_list.append(PRICE_RANGE_MAP[f["label"]])
#         elif f["param"]:
#             rh_list.append(f["param"])
#         else:
#             print(f"  ⚠️ Warning: No URL parameter mapping found for filter '{f['label']}'. Skipping.")

#     if rh_list:
#         # Join all selections into a single query string block separated by commas
#         queries['rh'] = [",".join(rh_list)]
        
#     # Reconstruct the tracking URL structure safely
#     new_query = urllib.parse.urlencode(queries, doseq=True)
#     final_url = urllib.parse.urlunparse((
#         parsed_url.scheme, parsed_url.netloc, parsed_url.path, 
#         parsed_url.params, new_query, parsed_url.fragment
#     ))
    
#     print("🚀 Injecting fully stacked parameters into browser context...")
#     driver.get(final_url)
#     wait_for_results(driver, wait)


# # ======================
# # COLLECT PRODUCT LINKS
# # ======================
# def collect_product_links(driver, wait, max_pages):
#     all_links = []
#     page = 1

#     while page <= max_pages:
#         print(f"\n📄 Gathering listing cards: Page {page}/{max_pages}...")
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
#         time.sleep(1.5)
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         time.sleep(1.5)

#         cards = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#         print(f"  Cards found on page: {len(cards)}")

#         for card in cards:
#             href = None
#             try:
#                 href = card.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
#             except Exception:
#                 pass
#             if not href:
#                 try:
#                     asin = card.get_attribute("data-asin")
#                     if asin:
#                         href = f"https://www.amazon.com/dp/{asin}"
#                 except Exception:
#                     pass

#             if href and "/dp/" in href:
#                 asin_part = href.split("/dp/")[1].split("/")[0].split("?")[0]
#                 clean = f"https://www.amazon.com/dp/{asin_part}"
#                 if clean not in all_links:
#                     all_links.append(clean)

#         try:
#             nxt = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next:not(.s-pagination-disabled)")
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", nxt)
#             time.sleep(1)
#             driver.execute_script("arguments[0].click();", nxt)
#             wait_for_results(driver, wait)
#             page += 1
#         except Exception:
#             break

#     return all_links


# # ======================
# # DEEP SCRAPE PRODUCT PAGE
# # ======================
# def scrape_product_detail(driver, url, index):
#     try:
#         driver.get(url)
#         time.sleep(3.5)

#         title = "N/A"
#         for sel in ["#productTitle", "h1 span#title", "h1.a-spacing-none span"]:
#             try:
#                 t = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                 if t:
#                     title = t
#                     break
#             except Exception:
#                 pass

#         price = "N/A"
#         price_selectors = [
#             "span.a-price span.a-offscreen",               
#             "#price_inside_buybox",                        
#             "#corePrice_feature_div span.a-offscreen",     
#             "#corePriceDisplay_desktop_feature_div span.a-offscreen", 
#             "span.a-price.apexPriceToPay span.a-offscreen"                             
#         ]
        
#         for sel in price_selectors:
#             try:
#                 v = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("innerHTML").strip()
#                 if v and ("$" in v or "PKR" in v or any(char.isdigit() for char in v)):
#                     price = v
#                     break
#             except Exception:
#                 try:
#                     v = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                     if v:
#                         price = v
#                         break
#                 except Exception:
#                     pass

#         stock = "N/A"
#         try:
#             avail = driver.find_element(By.ID, "availability").text.strip().lower()
#             if "out of stock" in avail or "currently unavailable" in avail:
#                 stock = "Out of Stock"
#             else:
#                 stock = "In Stock"
#         except Exception:
#             stock = "In Stock"

#         result = {"no": index + 1, "title": title, "price": price, "stock": stock, "link": url}
#         print(f"  ✅ [{index+1}] {title[:40]}... | {price} | {stock}")
#         return result
#     except Exception as e:
#         print(f"  ❌ [{index+1}] Failed: {e}")
#         return {"no": index+1, "title": "ERROR", "price": "N/A", "stock": "N/A", "link": url}


# # ======================
# # MAIN EXECUTION PIPELINE
# # ======================
# def main():
#     print("\n" + "═" * 62)
#     print("   🛒   AMAZON PRODUCT SCRAPER  —  URL Filter Stack Logic")
#     print("═" * 62)

#     query = input("\n  Enter product to search on Amazon: ").strip()
#     pages_raw = input("  How many pages to scrape? (default 1): ").strip()
#     max_pages = int(pages_raw) if pages_raw.isdigit() else 1

#     driver = create_driver()
#     wait   = WebDriverWait(driver, 15)

#     driver.get("https://www.amazon.com/")
#     time.sleep(2)

#     box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
#     box.clear()
#     box.send_keys(query)
#     box.send_keys(Keys.ENTER)
#     wait_for_results(driver, wait)

#     selected_filters = select_filters_interactively(driver)

#     # Apply all user selections instantly in a single page reload
#     if selected_filters:
#         apply_all_filters_via_url(driver, wait, selected_filters)
#     else:
#         print("\n⏭️ No filters chosen. Moving directly to extraction.")

#     print("\n🔗 Collecting product links...")
#     links = collect_product_links(driver, wait, max_pages)
#     print(f"\n📦 Total unique products located: {len(links)}")

#     if not links:
#         print("❌ Listing grid resulted empty. Stopping.")
#         driver.quit()
#         return

#     print("\n🕷️ Running deep page scraper processing loops...")
#     all_products = []
#     for i, url in enumerate(links):
#         print(f"\n🔄 Extraction processing: [{i+1}/{len(links)}]")
#         all_products.append(scrape_product_detail(driver, url, i))

#     with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
#         json.dump(all_products, f, indent=4, ensure_ascii=False)

#     driver.quit()
#     print(f"\n🎉 Scraping Completed! Details saved to ➔ {OUTPUT_FILE}")


# if __name__ == "__main__":
#     main()





# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import urllib.parse
# import time
# import json

# # ======================
# # CONFIG
# # ======================
# OUTPUT_FILE = "amazon_scraped_results.json"

# PRICE_RANGE_MAP = {
#     "Under $100":   "p_36:0-10000",
#     "$100 - $200":  "p_36:10000-20000",
#     "$200 - $500":  "p_36:20000-50000",
#     "$500 - $1000": "p_36:50000-100000",
#     "Over $1000":   "p_36:100000-",
# }


# # ======================
# # DRIVER SETUP
# # ======================
# def create_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     options.add_experimental_option("useAutomationExtension", False)
#     options.add_argument(
#         "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#         "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
#     )
#     return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# # ======================
# # WAIT HELPERS
# # ======================
# def wait_for_results(driver, wait):
#     try:
#         wait.until(EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "div[data-component-type='s-search-result'], #s-refinements")
#         ))
#         time.sleep(3)
#         print("  ✅ Results and sidebar settled.")
#     except Exception as e:
#         print(f"  ⚠️  Results grid timed out: {e}")


# def expand_all_see_more(driver):
#     try:
#         btns = driver.find_elements(
#             By.XPATH,
#             "//div[@id='s-refinements']//a[.//span[contains(text(),'See more')]]"
#             " | //span[text()='See more']/parent::a"
#         )
#         count = 0
#         for btn in btns:
#             try:
#                 driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
#                 time.sleep(0.1)
#                 driver.execute_script("arguments[0].click();", btn)
#                 time.sleep(0.3)
#                 count += 1
#             except Exception:
#                 pass
#         if count:
#             print(f"  📂 Expanded {count} hidden 'See more' section(s).")
#     except Exception:
#         pass


# # ======================
# # SCRAPE FILTERS (HIERARCHICAL STRUCTURE)
# # ======================
# def load_hierarchical_filters(driver):
#     structured_filters = {}
#     try:
#         groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[@role='group']")
#         if not groups:
#             groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[contains(@class, 'a-section')]")

#         for group in groups:
#             try:
#                 title = group.get_attribute("aria-labelledby")
#                 if title:
#                     title = driver.find_element(By.ID, title).text.strip()
#                 else:
#                     title = group.find_element(By.XPATH, ".//span[contains(@class, 'a-text-bold')]").text.strip()
#             except Exception:
#                 try:
#                     title = group.find_element(By.TAG_NAME, "h2").text.strip()
#                 except Exception:
#                     continue

#             if not title or title == "Unknown":
#                 continue

#             options = group.find_elements(By.XPATH, ".//li[contains(@id, 'p_')]//a | .//a[contains(@href, 'rh=')]")
#             if not options:
#                 options = group.find_elements(By.XPATH, ".//a")

#             cleaned_options = []
#             for option in options:
#                 text = option.text.strip().split("\n")[0].strip()
#                 href = option.get_attribute("href")
                
#                 if text and "See more" not in text and "See less" not in text and href:
#                     parsed_url = urllib.parse.urlparse(href)
#                     queries = urllib.parse.parse_qs(parsed_url.query)
#                     rh_param = queries.get('rh', [''])[0]
                    
#                     param_value = None
#                     if "p_" in rh_param:
#                         parts = rh_param.split(",")
#                         for part in parts:
#                             if "p_" in part:
#                                 param_value = part
                    
#                     if text not in [o['label'] for o in cleaned_options]:
#                         cleaned_options.append({"label": text, "param": param_value})

#             if cleaned_options:
#                 if title in structured_filters:
#                     structured_filters[title].extend(cleaned_options)
#                 else:
#                     structured_filters[title] = cleaned_options

#         return structured_filters
#     except Exception as e:
#         print(f"  ⚠️ Error parsing sidebar elements: {e}")
#         return {}


# # ======================
# # INTERACTIVE SELECTION
# # ======================
# def select_filters_interactively(driver):
#     print("\n  ⏳ Mapping Amazon sidebar options (loading ONCE from website)...")
#     expand_all_see_more(driver)
#     structured_filters = load_hierarchical_filters(driver)

#     selected_filters = []
#     if not structured_filters:
#         print("  ⚠️ No filters extracted. Continuing straight to link extraction.")
#         return selected_filters

#     categories = list(structured_filters.keys())

#     while True:
#         print("\n" + "═" * 62)
#         print("   🎛️   FILTER CATEGORIES (Cached State)")
#         print("═" * 62)
#         for i, cat in enumerate(categories, 1):
#             print(f"  [{i:>3}]  {cat} ({len(structured_filters[cat])} options)")
#         print(f"\n  [  0]  🚀 Done selecting — Apply Filters All At Once")
#         print("═" * 62)

#         while True:
#             cat_choice = input("\n  Select a category number ▶ ").strip()
#             if cat_choice == "0":
#                 return selected_filters
#             if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
#                 chosen_category = categories[int(cat_choice) - 1]
#                 break
#             print(f"  ❌ Invalid entry. Pick 0 or a valid index.")

#         sub_options = structured_filters[chosen_category]
        
#         print("\n" + "═" * 62)
#         print(f"   📂  OPTIONS FOR: {chosen_category.upper()}")
#         print("═" * 62)
#         for i, option_dict in enumerate(sub_options, 1):
#             option = option_dict["label"]
#             already_picked = any(f["section"] == chosen_category and f["label"] == option for f in selected_filters)
#             marker = "  ✔ (selected)" if already_picked else ""
#             print(f"  [{i:>3}]  {option}{marker}")
#         print("═" * 62)
#         print("  Enter index numbers separated by commas (e.g., 1, 3) or Enter to go back")

#         while True:
#             sub_choice = input("\n  Your selection ▶ ").strip()
#             if not sub_choice:
#                 break 

#             try:
#                 indices = [int(x.strip()) for x in sub_choice.split(",")]
#                 out_of_bounds = [i for i in indices if not (1 <= i <= len(sub_options))]
#                 if out_of_bounds:
#                     print(f"  ❌ Selection out of bounds.")
#                     continue

#                 for idx in indices:
#                     target_data = sub_options[idx - 1]
#                     entry = {
#                         "section": chosen_category, 
#                         "label": target_data["label"], 
#                         "param": target_data["param"]
#                     }
#                     if entry not in selected_filters:
#                         selected_filters.append(entry)
#                         print(f"  ✅ Staged: [{chosen_category}] ➔ {target_data['label']}")
#                 break
#             except ValueError:
#                 print("  ❌ Numbers only.")


# # ======================
# # URL INJECTION FILTER APPLICATION
# # ======================
# def apply_all_filters_via_url(driver, wait, selected_filters):
#     print(f"\n⚡ Processing URL modification with {len(selected_filters)} combined filters...")
#     current_url = driver.current_url
#     parsed_url = urllib.parse.urlparse(current_url)
#     queries = urllib.parse.parse_qs(parsed_url.query)
    
#     rh_list = []
#     existing_rh = queries.get('rh', [''])[0]
#     if existing_rh:
#         rh_list.append(existing_rh)

#     for f in selected_filters:
#         if f["section"] == "Price Range" and f["label"] in PRICE_RANGE_MAP:
#             rh_list.append(PRICE_RANGE_MAP[f["label"]])
#         elif f["param"]:
#             rh_list.append(f["param"])
#         else:
#             print(f"  ⚠️ Warning: No URL parameter mapping found for filter '{f['label']}'. Skipping.")

#     if rh_list:
#         queries['rh'] = [",".join(rh_list)]
        
#     new_query = urllib.parse.urlencode(queries, doseq=True)
#     final_url = urllib.parse.urlunparse((
#         parsed_url.scheme, parsed_url.netloc, parsed_url.path, 
#         parsed_url.params, new_query, parsed_url.fragment
#     ))
    
#     print("🚀 Injecting fully stacked parameters into browser context...")
#     driver.get(final_url)
#     wait_for_results(driver, wait)


# # ======================
# # COLLECT PRODUCT LINKS
# # ======================
# def collect_product_links(driver, wait, max_pages):
#     all_links = []
#     page = 1

#     while page <= max_pages:
#         print(f"\n📄 Gathering listing cards: Page {page}/{max_pages}...")
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
#         time.sleep(1.5)
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         time.sleep(1.5)

#         cards = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
#         print(f"  Cards found on page: {len(cards)}")

#         for card in cards:
#             href = None
#             try:
#                 href = card.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
#             except Exception:
#                 pass
#             if not href:
#                 try:
#                     asin = card.get_attribute("data-asin")
#                     if asin:
#                         href = f"https://www.amazon.com/dp/{asin}"
#                 except Exception:
#                     pass

#             if href and "/dp/" in href:
#                 asin_part = href.split("/dp/")[1].split("/")[0].split("?")[0]
#                 clean = f"https://www.amazon.com/dp/{asin_part}"
#                 if clean not in all_links:
#                     all_links.append(clean)

#         try:
#             nxt = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next:not(.s-pagination-disabled)")
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", nxt)
#             time.sleep(1)
#             driver.execute_script("arguments[0].click();", nxt)
#             wait_for_results(driver, wait)
#             page += 1
#         except Exception:
#             break

#     return all_links


# # ======================
# # DEEP SCRAPE PRODUCT PAGE
# # ======================
# def scrape_product_detail(driver, url, index):
#     try:
#         driver.get(url)
#         time.sleep(3.5)

#         # ── 1. TITLE EXTRACTION ──
#         title = "N/A"
#         for sel in ["#productTitle", "h1 span#title", "h1.a-spacing-none span"]:
#             try:
#                 t = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                 if t:
#                     title = t
#                     break
#             except Exception:
#                 pass

#         # ── 2. DISCOUNTED PRICE EXTRACTION (WHAT YOU PAY) ──
#         discounted_price = "N/A"
#         price_selectors = [
#             "span.apexPriceToPay span.a-offscreen",
#             "span.a-price.apexPriceToPay span.a-offscreen",
#             "#corePriceDisplay_desktop_feature_div span.a-price span.a-offscreen",
#             "#price_inside_buybox",
#             "#corePrice_feature_div span.a-offscreen"
#         ]
#         for sel in price_selectors:
#             try:
#                 p_text = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("innerHTML").strip()
#                 if p_text and any(char.isdigit() for char in p_text):
#                     discounted_price = p_text
#                     break
#             except Exception:
#                 try:
#                     p_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                     if p_text:
#                         discounted_price = p_text
#                         break
#                 except Exception:
#                     pass

#         # ── 3. DISCOUNT PERCENTAGE EXTRACTION ──
#         discount_percentage = "0%"
#         percentage_selectors = [
#             "span.savingPriceOverride",
#             "span.reinventPriceSavingsPercentageMargin",
#             ".priceSavingPriceOverride",
#             "[class*='savingsPercentage']"
#         ]
#         for sel in percentage_selectors:
#             try:
#                 pct_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                 if pct_text and "%" in pct_text:
#                     discount_percentage = pct_text.replace("-", "").strip()
#                     break
#             except Exception:
#                 pass

#         # ── 4. ACTUAL PRICE EXTRACTION (ORIGINAL PRICE) ──
#         actual_price = "N/A"
#         basis_selectors = [
#             "span.a-price.a-text-price span.a-offscreen",
#             "#corePriceDisplay_desktop_feature_div span.a-text-price span.a-offscreen",
#             "span.basisPrice span.a-offscreen",
#             "span.a-list-price"
#         ]
#         for sel in basis_selectors:
#             try:
#                 act_text = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("innerHTML").strip()
#                 if act_text and any(char.isdigit() for char in act_text):
#                     actual_price = act_text
#                     break
#             except Exception:
#                 try:
#                     act_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
#                     if act_text:
#                         actual_price = act_text
#                         break
#                 except Exception:
#                     pass

#         if actual_price == "N/A" and discounted_price != "N/A":
#             actual_price = discounted_price

#         # ── 5. STOCK CHECK ──
#         stock = "N/A"
#         try:
#             avail = driver.find_element(By.ID, "availability").text.strip().lower()
#             if "out of stock" in avail or "currently unavailable" in avail:
#                 stock = "Out of Stock"
#             else:
#                 stock = "In Stock"
#         except Exception:
#             stock = "In Stock"

#         result = {
#             "no":                   index + 1,
#             "title":                title,
#             "discounted_price":     discounted_price,
#             "discount_percentage":  discount_percentage,
#             "actual_price":         actual_price,
#             "stock":                stock,
#             "link":                 url,
#         }
#         print(f"  ✅ [{index+1}] {title[:30]}... | Pay: {discounted_price} | Save: {discount_percentage} | Orig: {actual_price}")
#         return result
#     except Exception as e:
#         print(f"  ❌ [{index+1}] Failed: {e}")
#         return {
#             "no": index+1, "title": "ERROR", 
#             "discounted_price": "N/A", "discount_percentage": "0%", "actual_price": "N/A", 
#             "stock": "N/A", "link": url
#         }


# # ======================
# # MAIN EXECUTION PIPELINE
# # ======================
# def main():
#     print("\n" + "═" * 62)
#     print("   🛒   AMAZON PRODUCT SCRAPER  —  URL Filter Stack Logic")
#     print("═" * 62)

#     query = input("\n  Enter product to search on Amazon: ").strip()
#     pages_raw = input("  How many pages to scrape? (default 1): ").strip()
#     max_pages = int(pages_raw) if pages_raw.isdigit() else 1

#     driver = create_driver()
#     wait   = WebDriverWait(driver, 15)

#     driver.get("https://www.amazon.com/")
#     time.sleep(2)

#     box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
#     box.clear()
#     box.send_keys(query)
#     box.send_keys(Keys.ENTER)
#     wait_for_results(driver, wait)

#     selected_filters = select_filters_interactively(driver)

#     if selected_filters:
#         apply_all_filters_via_url(driver, wait, selected_filters)
#     else:
#         print("\n⏭️ No filters chosen. Moving directly to extraction.")

#     print("\n🔗 Collecting product links...")
#     links = collect_product_links(driver, wait, max_pages)
#     print(f"\n📦 Total unique products located: {len(links)}")

#     if not links:
#         print("❌ Listing grid resulted empty. Stopping.")
#         driver.quit()
#         return

#     print("\n🕷️ Running deep page scraper processing loops...")
#     all_products = []
#     for i, url in enumerate(links):
#         print(f"\n🔄 Extraction processing: [{i+1}/{len(links)}]")
#         all_products.append(scrape_product_detail(driver, url, i))

#     with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
#         json.dump(all_products, f, indent=4, ensure_ascii=False)

#     driver.quit()
#     print(f"\n🎉 Scraping Completed! Details saved to ➔ {OUTPUT_FILE}")


# if __name__ == "__main__":
#     main()







from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse
import time
import random
import json

# ======================
# CONFIG
# ======================
OUTPUT_FILE = "amazon_scraped_results.json"

PRICE_RANGE_MAP = {
    "Under $100":   "p_36:0-10000",
    "$100 - $200":  "p_36:10000-20000",
    "$200 - $500":  "p_36:20000-50000",
    "$500 - $1000": "p_36:50000-100000",
    "Over $1000":   "p_36:100000-",
}


# ======================
# DRIVER SETUP
# ======================
def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    # Anti-bot options
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# ======================
# HUMAN-LIKE EXTRA ACTIONS
# ======================
def human_delay(min_sec=3.0, max_sec=6.0):
    """Pauses the script for a random amount of time to mimic human behavior."""
    sleep_time = random.uniform(min_sec, max_sec)
    time.sleep(sleep_time)


def human_scroll(driver):
    """Scrolls down the page smoothly in small increments instead of an instant jump."""
    total_height = int(driver.execute_script("return document.body.scrollHeight"))
    current_position = 0
    step = random.randint(200, 400)

    while current_position < total_height:
        current_position += step
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        time.sleep(random.uniform(0.2, 0.5))  # Brief micro-pauses while scrolling
        
        # Dynamically check if page height expanded
        total_height = int(driver.execute_script("return document.body.scrollHeight"))
        if current_position > 5000:  # Safety cap so it doesn't scroll infinitely on endless pages
            break


def simulate_human_mouse(driver):
    """Moves the cursor slightly to random spots on the page to trigger anti-bot hover listeners."""
    try:
        actions = ActionChains(driver)
        body = driver.find_element(By.TAG_NAME, "body")
        actions.move_to_element_with_offset(body, random.randint(10, 200), random.randint(10, 200))
        actions.perform()
    except Exception:
        pass


# ======================
# WAIT HELPERS
# ======================
def wait_for_results(driver, wait):
    try:
        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[data-component-type='s-search-result'], #s-refinements")
        ))
        human_delay(4.0, 7.0)  # Generous delay to let all images and assets settle naturally
        print("  ✅ Results and sidebar settled.")
    except Exception as e:
        print(f"  ⚠️  Results grid timed out: {e}")


def expand_all_see_more(driver):
    try:
        btns = driver.find_elements(
            By.XPATH,
            "//div[@id='s-refinements']//a[.//span[contains(text(),'See more')]]"
            " | //span[text()='See more']/parent::a"
        )
        count = 0
        for btn in btns:
            try:
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
                human_delay(0.5, 1.2)
                driver.execute_script("arguments[0].click();", btn)
                human_delay(0.5, 1.5)
                count += 1
            except Exception:
                pass
        if count:
            print(f"  📂 Expanded {count} hidden 'See more' section(s).")
    except Exception:
        pass


# ======================
# SCRAPE FILTERS (HIERARCHICAL STRUCTURE)
# ======================
def load_hierarchical_filters(driver):
    structured_filters = {}
    try:
        groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[@role='group']")
        if not groups:
            groups = driver.find_elements(By.XPATH, "//div[@id='s-refinements']//div[contains(@class, 'a-section')]")

        for group in groups:
            try:
                title = group.get_attribute("aria-labelledby")
                if title:
                    title = driver.find_element(By.ID, title).text.strip()
                else:
                    title = group.find_element(By.XPATH, ".//span[contains(@class, 'a-text-bold')]").text.strip()
            except Exception:
                try:
                    title = group.find_element(By.TAG_NAME, "h2").text.strip()
                except Exception:
                    continue

            if not title or title == "Unknown":
                continue

            options = group.find_elements(By.XPATH, ".//li[contains(@id, 'p_')]//a | .//a[contains(@href, 'rh=')]")
            if not options:
                options = group.find_elements(By.XPATH, ".//a")

            cleaned_options = []
            for option in options:
                text = option.text.strip().split("\n")[0].strip()
                href = option.get_attribute("href")
                
                if text and "See more" not in text and "See less" not in text and href:
                    parsed_url = urllib.parse.urlparse(href)
                    queries = urllib.parse.parse_qs(parsed_url.query)
                    rh_param = queries.get('rh', [''])[0]
                    
                    param_value = None
                    if "p_" in rh_param:
                        parts = rh_param.split(",")
                        for part in parts:
                            if "p_" in part:
                                param_value = part
                    
                    if text not in [o['label'] for o in cleaned_options]:
                        cleaned_options.append({"label": text, "param": param_value})

            if cleaned_options:
                if title in structured_filters:
                    structured_filters[title].extend(cleaned_options)
                else:
                    structured_filters[title] = cleaned_options

        return structured_filters
    except Exception as e:
        print(f"  ⚠️ Error parsing sidebar elements: {e}")
        return {}


# ======================
# INTERACTIVE SELECTION
# ======================
def select_filters_interactively(driver):
    print("\n  ⏳ Mapping Amazon sidebar options (loading ONCE from website)...")
    expand_all_see_more(driver)
    structured_filters = load_hierarchical_filters(driver)

    selected_filters = []
    if not structured_filters:
        print("  ⚠️ No filters extracted. Continuing straight to link extraction.")
        return selected_filters

    categories = list(structured_filters.keys())

    while True:
        print("\n" + "═" * 62)
        print("   🎛️   FILTER CATEGORIES (Cached State)")
        print("═" * 62)
        for i, cat in enumerate(categories, 1):
            print(f"  [{i:>3}]  {cat} ({len(structured_filters[cat])} options)")
        print(f"\n  [  0]  🚀 Done selecting — Apply Filters All At Once")
        print("═" * 62)

        while True:
            cat_choice = input("\n  Select a category number ▶ ").strip()
            if cat_choice == "0":
                return selected_filters
            if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
                chosen_category = categories[int(cat_choice) - 1]
                break
            print(f"  ❌ Invalid entry. Pick 0 or a valid index.")

        sub_options = structured_filters[chosen_category]
        
        print("\n" + "═" * 62)
        print(f"   📂  OPTIONS FOR: {chosen_category.upper()}")
        print("═" * 62)
        for i, option_dict in enumerate(sub_options, 1):
            option = option_dict["label"]
            already_picked = any(f["section"] == chosen_category and f["label"] == option for f in selected_filters)
            marker = "  ✔ (selected)" if already_picked else ""
            print(f"  [{i:>3}]  {option}{marker}")
        print("═" * 62)
        print("  Enter index numbers separated by commas (e.g., 1, 3) or Enter to go back")

        while True:
            sub_choice = input("\n  Your selection ▶ ").strip()
            if not sub_choice:
                break 

            try:
                indices = [int(x.strip()) for x in sub_choice.split(",")]
                out_of_bounds = [i for i in indices if not (1 <= i <= len(sub_options))]
                if out_of_bounds:
                    print(f"  ❌ Selection out of bounds.")
                    continue

                for idx in indices:
                    target_data = sub_options[idx - 1]
                    entry = {
                        "section": chosen_category, 
                        "label": target_data["label"], 
                        "param": target_data["param"]
                    }
                    if entry not in selected_filters:
                        selected_filters.append(entry)
                        print(f"  ✅ Staged: [{chosen_category}] ➔ {target_data['label']}")
                break
            except ValueError:
                print("  ❌ Numbers only.")


# ======================
# URL INJECTION FILTER APPLICATION
# ======================
def apply_all_filters_via_url(driver, wait, selected_filters):
    print(f"\n⚡ Processing URL modification with {len(selected_filters)} combined filters...")
    current_url = driver.current_url
    parsed_url = urllib.parse.urlparse(current_url)
    queries = urllib.parse.parse_qs(parsed_url.query)
    
    rh_list = []
    existing_rh = queries.get('rh', [''])[0]
    if existing_rh:
        rh_list.append(existing_rh)

    for f in selected_filters:
        if f["section"] == "Price Range" and f["label"] in PRICE_RANGE_MAP:
            rh_list.append(PRICE_RANGE_MAP[f["label"]])
        elif f["param"]:
            rh_list.append(f["param"])
        else:
            print(f"  ⚠️ Warning: No URL parameter mapping found for filter '{f['label']}'. Skipping.")

    if rh_list:
        queries['rh'] = [",".join(rh_list)]
        
    new_query = urllib.parse.urlencode(queries, doseq=True)
    final_url = urllib.parse.urlunparse((
        parsed_url.scheme, parsed_url.netloc, parsed_url.path, 
        parsed_url.params, new_query, parsed_url.fragment
    ))
    
    print("🚀 Injecting fully stacked parameters into browser context...")
    driver.get(final_url)
    wait_for_results(driver, wait)


# ======================
# COLLECT PRODUCT LINKS
# ======================
def collect_product_links(driver, wait, max_pages):
    all_links = []
    page = 1

    while page <= max_pages:
        print(f"\n📄 Gathering listing cards: Page {page}/{max_pages}...")
        
        human_scroll(driver)
        human_delay(2, 4)

        cards = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
        print(f"  Cards found on page: {len(cards)}")

        for card in cards:
            href = None
            try:
                href = card.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
            except Exception:
                pass
            if not href:
                try:
                    asin = card.get_attribute("data-asin")
                    if asin:
                        href = f"https://www.amazon.com/dp/{asin}"
                except Exception:
                    pass

            if href and "/dp/" in href:
                asin_part = href.split("/dp/")[1].split("/")[0].split("?")[0]
                clean = f"https://www.amazon.com/dp/{asin_part}"
                if clean not in all_links:
                    all_links.append(clean)

        try:
            nxt = driver.find_element(By.CSS_SELECTOR, "a.s-pagination-next:not(.s-pagination-disabled)")
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", nxt)
            human_delay(1.5, 3.0)
            driver.execute_script("arguments[0].click();", nxt)
            wait_for_results(driver, wait)
            page += 1
        except Exception:
            break

    return all_links


# ======================
# DEEP SCRAPE PRODUCT PAGE
# ======================
def scrape_product_detail(driver, url, index):
    try:
        driver.get(url)
        human_delay(5.0, 9.0)
        simulate_human_mouse(driver)

        # ── 1. TITLE EXTRACTION ──
        title = "N/A"
        for sel in ["#productTitle", "h1 span#title", "h1.a-spacing-none span"]:
            try:
                t = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
                if t:
                    title = t
                    break
            except Exception:
                pass

        # Internal validation helper to clean prices into floats for comparison math
        def clean_to_float(price_str):
            if not price_str or price_str == "N/A":
                return 0.0
            cleaned = "".join(c for c in price_str if c.isdigit() or c == '.')
            try:
                return float(cleaned)
            except ValueError:
                return 0.0

        # ── 2. DISCOUNTED PRICE EXTRACTION (WHAT YOU PAY) ──
        discounted_price = "N/A"
        price_selectors = [
            "span.apexPriceToPay span.a-offscreen",
            "span.a-price.apexPriceToPay span.a-offscreen",
            "#corePriceDisplay_desktop_feature_div span.a-price span.a-offscreen",
            "#price_inside_buybox",
            "#corePrice_feature_div span.a-offscreen"
        ]
        for sel in price_selectors:
            try:
                # Prioritize .text / get_attribute("textContent") to completely prevent &nbsp; strings
                p_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
                if not p_text:
                    p_text = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("textContent").strip()
                
                if p_text and any(char.isdigit() for char in p_text):
                    discounted_price = p_text.replace("\n", " ")
                    break
            except Exception:
                pass

        # ── 3. DISCOUNT PERCENTAGE EXTRACTION ──
        discount_percentage = "0%"
        percentage_selectors = [
            "span.savingPriceOverride",
            "span.reinventPriceSavingsPercentageMargin",
            ".priceSavingPriceOverride",
            "[class*='savingsPercentage']"
        ]
        for sel in percentage_selectors:
            try:
                pct_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
                if pct_text and "%" in pct_text:
                    discount_percentage = pct_text.replace("-", "").strip()
                    break
            except Exception:
                pass

        # ── 4. ACTUAL PRICE EXTRACTION (ORIGINAL PRICE) ──
        actual_price = "N/A"
        basis_selectors = [
            "span.a-price.a-text-price span.a-offscreen",
            "#corePriceDisplay_desktop_feature_div span.a-text-price span.a-offscreen",
            "span.basisPrice span.a-offscreen",
            "span.a-list-price"
        ]
        for sel in basis_selectors:
            try:
                act_text = driver.find_element(By.CSS_SELECTOR, sel).text.strip()
                if not act_text:
                    act_text = driver.find_element(By.CSS_SELECTOR, sel).get_attribute("textContent").strip()
                
                if act_text and any(char.isdigit() for char in act_text):
                    actual_price = act_text.replace("\n", " ")
                    break
            except Exception:
                pass

        # ── 5. DATA ANOMALY INTEGRITY FILTER ──
        disc_val = clean_to_float(discounted_price)
        act_val = clean_to_float(actual_price)

        # Logical boundary constraints check: fixes multi-pack anomaly bugs
        if actual_price == "N/A" or act_val <= disc_val or discount_percentage == "0%":
            actual_price = discounted_price
            discount_percentage = "0%"

        # ── 6. STOCK CHECK ──
        stock = "N/A"
        try:
            avail = driver.find_element(By.ID, "availability").text.strip().lower()
            if "out of stock" in avail or "currently unavailable" in avail:
                stock = "Out of Stock"
            else:
                stock = "In Stock"
        except Exception:
            stock = "In Stock"

        # ── 7. PRODUCT RATING EXTRACTION ──
        rating = "N/A"
        rating_selectors = [
            "#acrPopover span.a-icon-alt",
            "#acrPopover",
            "span.a-icon-alt"
        ]
        for sel in rating_selectors:
            try:
                r_el = driver.find_element(By.CSS_SELECTOR, sel)
                r_text = r_el.get_attribute("textContent").strip()
                if r_text and any(char.isdigit() for char in r_text):
                    rating = r_text
                    break
            except Exception:
                pass

        # ── 8. PRODUCT MAIN IMAGE URL EXTRACTION ──
        image_url = "N/A"
        image_selectors = [
            "div#imgTagWrapperId img",
            "#landingImage",
            "img#main-image"
        ]
        for sel in image_selectors:
            try:
                img_el = driver.find_element(By.CSS_SELECTOR, sel)
                src = img_el.get_attribute("src")
                if src and src.startswith("http"):
                    image_url = src
                    break
            except Exception:
                pass

        result = {
            "no":                   index + 1,
            "title":                title,
            "discounted_price":     discounted_price,
            "discount_percentage":  discount_percentage,
            "actual_price":         actual_price,
            "rating":               rating,
            "stock":                stock,
            "image_url":            image_url,
            "link":                 url,
        }
        print(f"  ✅ [{index+1}] {title[:20]}... | Pay: {discounted_price} | Save: {discount_percentage}")
        return result
    except Exception as e:
        print(f"  ❌ [{index+1}] Failed: {e}")
        return {
            "no": index+1, "title": "ERROR", 
            "discounted_price": "N/A", "discount_percentage": "0%", "actual_price": "N/A", 
            "rating": "N/A", "stock": "N/A", "image_url": "N/A", "link": url
        }


# ======================
# MAIN EXECUTION PIPELINE
# ======================
def main():
    print("\n" + "═" * 62)
    print("   🛒   AMAZON PRODUCT SCRAPER  —  Anti-Bot Protection Logic")
    print("═" * 62)

    query = input("\n  Enter product to search on Amazon: ").strip()
    pages_raw = input("  How many pages to scrape? (default 1): ").strip()
    max_pages = int(pages_raw) if pages_raw.isdigit() else 1

    driver = create_driver()
    wait   = WebDriverWait(driver, 15)

    driver.get("https://www.amazon.com/")
    human_delay(2, 4)

    box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
    box.clear()
    human_delay(0.5, 1.5)
    box.send_keys(query)
    human_delay(0.5, 1.2)
    box.send_keys(Keys.ENTER)
    wait_for_results(driver, wait)

    selected_filters = select_filters_interactively(driver)

    if selected_filters:
        apply_all_filters_via_url(driver, wait, selected_filters)
    else:
        print("\n⏭️ No filters chosen. Moving directly to extraction.")

    print("\n🔗 Collecting product links...")
    links = collect_product_links(driver, wait, max_pages)
    print(f"\n📦 Total unique products located: {len(links)}")

    if not links:
        print("❌ Listing grid resulted empty. Stopping.")
        driver.quit()
        return

    print("\n🕷️ Running deep page scraper processing loops...")
    all_products = []
    for i, url in enumerate(links):
        print(f"\n🔄 Extraction processing: [{i+1}/{len(links)}]")
        all_products.append(scrape_product_detail(driver, url, i))
        human_delay(2.0, 5.0)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=4, ensure_ascii=False)

    driver.quit()
    print(f"\n🎉 Scraping Completed! Details saved to ➔ {OUTPUT_FILE}")


if __name__ == "__main__":
    main()




