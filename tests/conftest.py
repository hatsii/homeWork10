import pytest
from selene import browser

@pytest.fixture(scope='function')
def setup_browser():
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.timeout = 4
    yield
    browser.quit()