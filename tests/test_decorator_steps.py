from selene import by, browser, be, have
import allure

@allure.title("Check github repository")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature('GitHub issue')

@allure.step('Open Github page')
def open_github_page():
    browser.open("https://github.com")

@allure.step('search repository github')
def search_repository():
    browser.element(".search-input").click()
    browser.element("#query-builder-test").send_keys("eroshenkoam/xcresults")

@allure.step('open repository github')
def open_repository():
    browser.element("#query-builder-test").press_enter()


@allure.step('Open issue github')
def open_issue():
    browser.element(by.link_text("eroshenkoam/xcresults")).click()
    browser.element("#issues-tab").click()


@allure.step('Check issue github')
def check_issue():
    browser.element(by.text('Support distribution via Homebrew')).should(be.visible)



def test_github_decorator_steps(setup_browser):
    open_github_page()
    search_repository()
    open_repository()
    open_issue()
    check_issue()





