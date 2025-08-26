import os
from datetime import datetime

import pytest
import time

from selenium import webdriver

from selenium.webdriver.chrome.service import Service

driver = None


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="class")
def setup():
    print("This is setup method, I will execute first")
    yield
    print("\n Executed after the test, in the last")


@pytest.fixture()
def loadData():
    print("Sending the data")
    return ["Praveen", "Kumar", "Praveenkumar@gmail.com"]


@pytest.fixture(params=[("Chrome", "Praveen", "Kumar"), ("Firefox", "Prashant", "Kumar"), ("IE", "Badiger", "Kumar")])
def crossBrowser(request):
    return request.param


@pytest.fixture(scope="function")
def browser_instance(request):
    global driver
    browsername = request.config.getoption("browser_name")
    service_obj = Service()
    if browsername == "chrome":
        driver = webdriver.Chrome(service=service_obj)
    elif browsername == "firefox":
        driver = webdriver.Firefox(service=service_obj)
    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver
    driver.close()


@pytest.hookimpl( hookwrapper=True )
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    print("HIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII")
    pytest_html = item.config.pluginmanager.getplugin( 'html' )
    outcome = yield
    report = outcome.get_result()
    extra = getattr( report, 'extra', [] )

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr( report, 'wasxfail' )
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join( os.path.dirname( __file__ ), 'reports' )
            #reports_dir = os.path.join("../", 'reports')
            file_name = os.path.join( reports_dir, report.nodeid.replace( "::", "_" ) + ".png" )
            print( "file name is " + file_name )
            _capture_screenshot( file_name )
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append( pytest_html.extras.html( html ) )
        report.extras = extra


def _capture_screenshot(file_name):

    print("6 HIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII")
    driver.get_screenshot_as_file(file_name)
