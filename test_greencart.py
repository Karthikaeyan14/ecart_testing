from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pythonProject3.greenkart import proceed


def test_greencart(setup):
    driver = setup
    wait = WebDriverWait(driver, 10)

    search = driver.find_element(By.CSS_SELECTOR, 'input[type="search"]')
    search.send_keys("cu")

    '''products = wait.until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[@class='product']"))
    )
    count = len(products)
    print("Length:", count)
    assert count > 0, "No products found"
    '''
    #products=driver.find_elements(By.XPATH,"//div[@class='product']")
    products=wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[@class='product']")))
    count=len(products)
    print("Length:",count)
    assert count>0,'No products found'

    cart_count = 0

    for product in products:
        add_btn = product.find_element(By.XPATH, ".//button[text()='ADD TO CART']")
        add_btn.click()
        cart_count += 1

    print("Items added:", cart_count)

    prices=driver.find_elements(By.XPATH,"//div[@class='product']//p[@class='product-price']")
    print(len(prices))
    total=0
    for price in prices:
        total+=int(price.text)
    print("Total:",total)

    amount=driver.find_element(By.CSS_SELECTOR,'tbody tr:nth-child(2) td:nth-child(3)')
    print("Amount: ",int(amount.text))


    cart=driver.find_element(By.CSS_SELECTOR,'img[alt="Cart"]')
    cart.click()

    ptc=driver.find_element(By.XPATH,'//button[text()="PROCEED TO CHECKOUT"]')
    ptc.click()

    url=wait.until(EC.url_contains("https://rahulshettyacademy.com/seleniumPractise/#/cart"))
    placeorder=driver.find_element(By.XPATH,"//button[text()='Place Order']")
    placeorder.click()

    country=driver.find_element(By.XPATH,"//select[@style='width: 200px;']").send_keys('India')

    proceed=wait.until(EC.element_to_be_clickable((By.XPATH,'//button[text()="Proceed"]')))
    proceed.click()
    error=wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.errorAlert')))
    print(error.text)



