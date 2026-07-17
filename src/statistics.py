class Statistics:

    def calculate(self, test_cases):

        total = len(test_cases)

        passed = sum(1 for tc in test_cases if tc["Status"] == "PASS")
        failed = sum(1 for tc in test_cases if tc["Status"] == "FAIL")
        skipped = sum(1 for tc in test_cases if tc["Status"] == "SKIPPED")

        executed = passed + failed

        execution_percentage = (executed / total) * 100
        pass_percentage = (passed / total) * 100
        fail_percentage = (failed / total) * 100

        return {
            "Total": total,
            "PASS": passed,
            "FAIL": failed,
            "SKIPPED": skipped,
            "Execution%": execution_percentage,
            "Pass%": pass_percentage,
            "Fail%": fail_percentage
        }