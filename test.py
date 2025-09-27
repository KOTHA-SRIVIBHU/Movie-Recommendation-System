from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Launch Chrome
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000/")

wait = WebDriverWait(driver, 10)

# -------- Positive Test Case --------
search_box = wait.until(EC.presence_of_element_located((By.ID, "movie-input")))
search_box.send_keys("Avatar")

submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submit-button")))
submit_button.click()

# Wait for recommendations to appear
recommendations = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "recommendation-item")))
print("=== Positive Test Output: Recommendations for 'Avatar' ===")
for rec in recommendations:
    print("-", rec.text)

# -------- Negative Test Case --------
# Refetch the input and button to avoid stale reference
search_box = wait.until(EC.presence_of_element_located((By.ID, "movie-input")))
search_box.clear()
search_box.send_keys("XYZ123")

submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submit-button")))
submit_button.click()

# Wait for error message to appear
message = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".p-4")))
print("\n=== Negative Test Output ===")
print(message.text)



# Close browser
driver.quit()
