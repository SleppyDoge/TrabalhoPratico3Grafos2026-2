import pathlib
import unittest
from main import Solve
from aux.parameterized import parameterized


class TestAdd(unittest.TestCase):
    @parameterized.expand([[f"{x}_case", f"{x}.in", f"{x}.out"] for x in range(1, 18)])
    def test_cases(self, name: str, file_in: str, file_out: str):
        solver = Solve()
        data_path = pathlib.Path("../dados/")
        with open(data_path / file_in, "r") as file:
            data_entry = file.read()
        with open(data_path / file_out, "r") as file:
            data_out = file.read()
        self.assertEqual(solver.solve(data_entry), data_out.strip())


if __name__ == "__main__":
    unittest.main()
