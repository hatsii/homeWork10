from selene import by, browser, be, have
import allure

@allure.title("Check github repository")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature('GitHub issue')

def test_github_lambda_steps(setup_browser):
    with allure.step("Open Github Page"):
        browser.open("https://github.com")

    with allure.step("Search Repository"):
        browser.element(".search-input").click()
        browser.element("#query-builder-test").send_keys("eroshenkoam/xcresults")

    with allure.step("Open repository"):
        browser.element("#query-builder-test").press_enter()

    with allure.step("Open issue"):
        browser.element(by.link_text("eroshenkoam/xcresults")).click()
        browser.element("#issues-tab").click()


    with allure.step("Check issue"):
        browser.element(by.text('Support distribution via Homebrew')).should(be.visible)





