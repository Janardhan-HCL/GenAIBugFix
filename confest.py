import sys

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


SEARCH_QUERY = "Python Selenium"
PAGE_TIMEOUT = 15
RESULT_TIMEOUT = 20
CHALLENGE_MARKERS = (
    "unusual traffic",
    "automated queries",
    "automated requests",
    "our systems have detected",
    "verify you are human",
    "verify you're human",
    "not a robot",
)


class AutomatedTrafficChallengeError(RuntimeError):
    pass


def has_automated_traffic_challenge(driver):
    if "/sorry/" in driver.current_url.lower():
        return True

    page_text = driver.find_element(By.TAG_NAME, "body").text.lower()
    return any(marker in page_text for marker in CHALLENGE_MARKERS)


def wait_for_google_condition(driver, condition, description, timeout):
    try:
        WebDriverWait(driver, timeout).until(
            lambda browser: has_automated_traffic_challenge(browser)
            or condition(browser)
        )
    except TimeoutException as error:
        raise TimeoutException(
            "Timed out waiting for {}.".format(description)
        ) from error

    if has_automated_traffic_challenge(driver):
        raise AutomatedTrafficChallengeError(
            "Google presented an automated-traffic challenge; no results were processed."
        )


def main():
    driver = None
    exit_code = 0
    try:
        driver = webdriver.Chrome()
        driver.get("https://www.google.com")

        wait_for_google_condition(
            driver,
            lambda browser: browser.find_elements(By.NAME, "q"),
            "Google search field",
            PAGE_TIMEOUT,
        )
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys(SEARCH_QUERY)
        search_box.send_keys(Keys.RETURN)

        wait_for_google_condition(
            driver,
            lambda browser: browser.find_elements(By.CSS_SELECTOR, "#search a h3"),
            "Google search results",
            RESULT_TIMEOUT,
        )
        print(driver.title)
    except AutomatedTrafficChallengeError as error:
        print("Error: {}".format(error), file=sys.stderr)
        exit_code = 1
    except WebDriverException as error:
        print("Error: Google search failed: {}".format(error), file=sys.stderr)
        exit_code = 1
    finally:
        if driver is not None:
            try:
                driver.quit()
            except WebDriverException as error:
                print(
                    "Error: Failed to close Google Chrome: {}".format(error),
                    file=sys.stderr,
                )
                exit_code = 1

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
