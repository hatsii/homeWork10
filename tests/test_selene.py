from selene import by, browser, be, have

def test_github(setup_browser):

    browser.open("https://github.com")
    browser.element(".search-input").click()
    browser.element("#query-builder-test").send_keys("eroshenkoam/xcresults")
    browser.element("#query-builder-test").press_enter()
    browser.element(by.link_text("eroshenkoam/xcresults")).click()
    browser.element("#issues-tab").click()
    browser.element(by.text('Support distribution via Homebrew')).should(be.visible)