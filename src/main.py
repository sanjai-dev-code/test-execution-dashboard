from csv_reader import CSVReader
from statistics import Statistics
from report_generator import ReportGenerator
from logger import logger


def main():

    logger.info("Execution Started")

    reader = CSVReader()

    test_cases = reader.read_csv("data/test_results.csv")

    stats = Statistics().calculate(test_cases)

    print("=" * 40)
    print("TEST EXECUTION DASHBOARD")
    print("=" * 40)

    for key, value in stats.items():
        print(f"{key:<15}: {value}")

    report = ReportGenerator()

    report.generate_text(stats)
    report.generate_csv(stats)
    report.generate_html(stats)

    logger.info("Reports Generated Successfully")


if __name__ == "__main__":
    main()