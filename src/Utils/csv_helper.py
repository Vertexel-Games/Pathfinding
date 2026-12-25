import csv
from typing import Any

import pandas


class CSVHelper:
    @staticmethod
    def write_row(file: str, values: list[Any]):
        with open(file, mode="a", newline='') as fi:
            writer = csv.writer(fi, delimiter=',', quotechar='"', quoting=csv.QUOTE_ALL)
            writer.writerow(values)

    @staticmethod
    def read(file: str) -> pandas.DataFrame:
        return pandas.read_csv(file)
