import pytest
### The name of the class should start with Test
@pytest.mark.usefixtures("setup")
class Testmatrix:
    def test_demotest1(self):
        print("\n This is demo test1 executed after setup")

    def test_demotest2(self):
        print("\n This is demo test2 executed after setup")

    def test_demotest3(self):
        print("\n This is demo test3 executed after setup")

    def test_demotest4(self):
        print("\n This is demo test4 executed after setup")

    def test_demotest5(self):
        print("\n This is demo test5 executed after setup")

