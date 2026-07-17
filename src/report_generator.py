import csv
import os


class ReportGenerator:

    def generate_text(self, stats):

        os.makedirs("reports", exist_ok=True)

        with open("reports/dashboard.txt", "w") as file:

            file.write("TEST EXECUTION DASHBOARD\n\n")

            for key, value in stats.items():
                file.write(f"{key} : {value}\n")

    def generate_csv(self, stats):

        with open("reports/dashboard.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Metric", "Value"])

            for key, value in stats.items():
                writer.writerow([key, value])

    def generate_html(self, stats):

        html = """
        <html>
        <head>
        <title>Test Execution Dashboard</title>
        </head>
        <body>

        <h1>Test Execution Dashboard</h1>

        <table border="1" cellpadding="8">

        <tr>
        <th>Metric</th>
        <th>Value</th>
        </tr>
        """

        for key, value in stats.items():
            html += f"<tr><td>{key}</td><td>{value}</td></tr>"

        html += """
        </table>

        </body>
        </html>
        """

        with open("reports/dashboard.html", "w") as file:
            file.write(html)