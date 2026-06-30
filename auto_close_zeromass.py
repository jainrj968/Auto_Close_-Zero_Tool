import os
import csv
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
CSV_PATH = "tickets.csv"
ZEROMASS_URL = "https://bls.zeromass.in/bls-it-support/login"

def close_ticket(driver, ticket_number):
    wait = WebDriverWait(driver, 40)

    print(f"[INFO] Processing ticket {ticket_number}")

    # 1️⃣ Click Pending Tickets
    pending_btn = wait.until(
        EC.presence_of_element_located(
        (By.XPATH, "//a[contains(text(),'Pending Tickets')]")
    )
)

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", pending_btn)
    time.sleep(1)
    driver.execute_script("window.scrollBy(0, -100);")

    driver.execute_script("arguments[0].click();", pending_btn)

    # 2️⃣ Search ticket
    search_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//input[@aria-controls='ticketsListTable']")
        )
    )

    search_box.clear()
    search_box.send_keys(ticket_number)

    wait.until(
        EC.text_to_be_present_in_element(
            (By.XPATH, "//table[@id='ticketsListTable']"),
            ticket_number
        )
    )

    # 3️⃣ Click Info button
    ticket_row = driver.find_element(
        By.XPATH,
        f"//table[@id='ticketsListTable']//tr[td[contains(.,'{ticket_number}')]]"
    )

    info_button = ticket_row.find_element(
        By.XPATH,
        ".//a[contains(@class,'viewTicket')]"
    )

    driver.execute_script("arguments[0].click();", info_button)
    print("[INFO] Opened ticket details")

    # ✅ WAIT UNTIL FORM LOADS PROPERLY
    wait.until(EC.visibility_of_element_located((By.ID, "submitBtnIt")))
    time.sleep(1)

    # 4️⃣ Assign dropdown
    assign_box = wait.until(
        EC.element_to_be_clickable((By.ID, "select2-itEmployee-container"))
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", assign_box)
    time.sleep(0.5)
    assign_box.click()

    search_input = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@class='select2-search__field']")
        )
    )

    search_input.send_keys("XT-XtraNet Support Team")
    search_input.send_keys(Keys.ENTER)

    print("[INFO] Assigned to XT-XtraNet Support Team")

    # 5️⃣ Priority
    priority_remark = wait.until(
        EC.element_to_be_clickable((By.ID, "priorityRemark"))
    )
    priority_remark.clear()
    priority_remark.send_keys("P3")

    print("[INFO] Priority remark filled")

    # 6️⃣ Status
    status_dropdown = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//select[contains(@name,'Status')]"))
    )
    Select(status_dropdown).select_by_visible_text("SOLVED")

    print("[INFO] Status changed to SOLVED")

    # 7️⃣ KEDB
    known_error_dropdown = wait.until(
        EC.element_to_be_clickable((By.ID, "kedb"))
    )
    Select(known_error_dropdown).select_by_value("0")

    print("[INFO] Known Error DB set to No")

    # 8️⃣ Solution
    solution_box = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[@class='note-editable']"))
    )
    solution_box.click()
    driver.execute_script("arguments[0].innerHTML = '';", solution_box)
    solution_box.send_keys("Solved")

    print("[INFO] Solution filled")

    # 9️⃣ Submit
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "submitBtnIt"))
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    time.sleep(1)
    submit_btn.click()

    print(f"✅ Ticket {ticket_number} closed successfully\n")

    # Wait until back to list
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//a[contains(text(),'Pending Tickets')]")
        )
    )
    time.sleep(2)
def mark_in_progress(driver, ticket_number, comment_text):
    wait = WebDriverWait(driver, 40)

    print(f"[INFO] Processing ticket {ticket_number} for IN PROGRESS")

    # 1️⃣ Click Pending Tickets
    pending_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Pending Tickets')]")
        )
    )
    pending_btn.click()

    # 2️⃣ Search ticket
    search_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//input[@aria-controls='ticketsListTable']")
        )
    )

    search_box.clear()
    search_box.send_keys(ticket_number)

    wait.until(
        EC.text_to_be_present_in_element(
            (By.XPATH, "//table[@id='ticketsListTable']"),
            ticket_number
        )
    )

    # 3️⃣ Click Info button
    ticket_row = driver.find_element(
        By.XPATH,
        f"//table[@id='ticketsListTable']//tr[td[contains(.,'{ticket_number}')]]"
    )

    info_button = ticket_row.find_element(
        By.XPATH,
        ".//a[contains(@class,'viewTicket')]"
    )

    driver.execute_script("arguments[0].click();", info_button)
    print("[INFO] Opened ticket details")

    wait.until(EC.visibility_of_element_located((By.ID, "submitBtnIt")))
    time.sleep(1)

    # 4️⃣ Assign to XTRANET
    assign_box = wait.until(
        EC.element_to_be_clickable((By.ID, "select2-itEmployee-container"))
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", assign_box)
    assign_box.click()

    search_input = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@class='select2-search__field']")
        )
    )

    search_input.send_keys("XT-XtraNet Support Team")
    search_input.send_keys(Keys.ENTER)

    print("[INFO] Assigned to XT-XtraNet Support Team")

    # 5️⃣ Change Status → IN PROGRESS
    status_dropdown = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//select[contains(@name,'Status')]"))
    )

    Select(status_dropdown).select_by_visible_text("IN PROGRESS")
    # 6️⃣ Add Comment
    comment_box = wait.until(
    EC.element_to_be_clickable((By.ID, "ticketComment"))
)
    comment_box.clear()

    if comment_text:
        comment_box.send_keys(comment_text)
    else:
        comment_box.send_keys("Work in progress")

    print("[INFO] Comment added")

    print("[INFO] Status changed to IN PROGRESS")

    # 6️⃣ Submit
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "submitBtnIt"))
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    time.sleep(1)
    submit_btn.click()

    print(f"✅ Ticket {ticket_number} marked as IN PROGRESS\n")

    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//a[contains(text(),'Pending Tickets')]")
        )
    )
    time.sleep(2)
def auto_login(driver):
        wait = WebDriverWait(driver, 40)

        print("[INFO] Attempting auto login...")

        username = wait.until(EC.element_to_be_clickable((By.ID, "username")))
        password = wait.until(EC.element_to_be_clickable((By.ID, "password")))

        username.send_keys(os.getenv("ZEROMASS_USER"))
        password.send_keys(os.getenv("ZEROMASS_PASS"))

        login_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        login_btn.click()

        # Handle CAPTCHA manually if needed
        input("👉 Solve CAPTCHA if any, then press ENTER...")

        # IMPORTANT: Wait for dashboard ONLY (NOT Pending Tickets)
        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//a[contains(text(),'Pending Tickets')]")
            )
        )

        print("✅ Login successful (Dashboard loaded)")
def main():
    tickets = []

    with open(CSV_PATH, newline="", encoding="latin-1", errors="ignore") as file:
        reader = csv.DictReader(file)
        for row in reader:
            ticket_number = row["TicketNumber"].strip()
            status_value = row["Status"].strip().lower()

            comment_value = row["Comment"].strip()
            if not ticket_number or not status_value:
                continue

            tickets.append((ticket_number, status_value, comment_value))

    if not tickets:
        print("No tickets found in CSV.")
        return

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(ZEROMASS_URL)
    auto_login(driver)

    for ticket, status, comment in tickets:
        try:
            if status == "closed":
                close_ticket(driver, ticket)

            elif status == "in progress":
                mark_in_progress(driver, ticket, comment)

            else:
                print(f"⚠️ Skipping ticket {ticket} (Unknown status: {status})")

        except Exception as e:
            print(f"❌ Error while processing ticket {ticket}")
            print(e)
            continue

    input("🎉 All tickets processed. Press ENTER to close.")
    driver.quit()

if __name__ == "__main__":
    main()
