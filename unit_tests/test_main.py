from tasks.task1 import sort_num
from tasks.task2 import *


class Test_Tasks:
    # Testing for task 1
    def test_task1(self):
        assert sort_num(2222) == 2222
        assert sort_num(3056) == 6530
        assert sort_num(1234) == 4321
        assert sort_num(0000) == 0000
        assert sort_num(2020) == 2200
        assert sort_num(2200) == 2200

    # Testing for Task 2
    def test_task2(self):
        assert findgcd([10, 30, 15, 8, 2, 9]) == 1
        assert findlcm([10, 30, 15, 8, 2, 9]) == 360

        assert findgcd([3, 6, 9, 27]) == 3
        assert findlcm([3, 6, 9, 27]) == 54

        assert findgcd([0, 10, 30, 15, 8, 2, 9, 0]) == "Undefined because array contains zeroes"
        assert findlcm([0, 10, 30, 15, 8, 2, 9, 0]) == "Undefined because array contains zeroes"

        assert findgcd([0, 0, 0, 0, 0]) == "Undefined because array contains zeroes"
        assert findlcm([0, 0, 0, 0, 0]) == "Undefined because array contains zeroes"

        assert findgcd([7, 11, 13]) == 1
        assert findlcm([7, 11, 13]) == 1001
