import pathlib
import unittest
from time import perf_counter
from main import Solve
from auxiliar_codes.parameterized import parameterized


class TestSolve(unittest.TestCase):
    @parameterized.expand([[f"{x}_case", f"{x}.in", f"{x}.out"] for x in range(1, 18)])
    def test_cases(self, name: str, file_in: str, file_out: str):
        solver = Solve()
        data_path = pathlib.Path("../dados/")
        with open(data_path / file_in, "r") as file:
            data_entry = file.read()
        with open(data_path / file_out, "r") as file:
            data_out = file.read()
        self.assertEqual(solver.solve(data_entry), data_out.strip())

    def test_entry(self):
        solver = Solve()
        text = """
        4 6 3
        1 2 1
        1 3 3
        2 3 2
        2 4 6
        3 2 8
        3 4 1\n
        """
        n, m, k, arestas = solver.parse_entry(text)
        self.assertEqual(n, 4)
        self.assertEqual(m, 6)
        self.assertEqual(k, 3)
        self.assertEqual(
            arestas, [(1, 2, 1), (1, 3, 3), (2, 3, 2), (2, 4, 6), (3, 2, 8), (3, 4, 1)]
        )

    def test_exit(self):
        solver = Solve()
        text = [4, 4, 7]
        result = solver.parse_exit(text)
        self.assertEqual(result, "4 4 7")


if __name__ == "__main__":
    unittest.main()
