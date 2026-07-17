import csv


class CSVReader:

    def read_csv(self, file_path):
        test_cases = []

        with open(file_path, newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                test_cases.append(row)

        return test_cases