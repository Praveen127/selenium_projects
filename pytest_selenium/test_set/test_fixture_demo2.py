import pytest


#@pytest.mark.usefixtures("loadData")
class TestExamples2:
    def test_getdata(self,loadData):
        print(loadData[0])
        print(loadData[1])
        print(loadData[2])

    def test_crossBrowser_Demmo1(self,crossBrowser):
        print(crossBrowser)