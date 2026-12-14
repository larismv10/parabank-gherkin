
from datetime import datetime
from html import escape
from pathlib import Path


class LogSystem:

    def __init__(self, output_dir="reports"):
        self.output_dir = Path(output_dir)
        self.logs = []
        self.test_passed = True
        self.start_time = None
        self.test_name = "Teste"

    def start(self, test_name):
        self.test_name = test_name
        self.start_time = datetime.now()
        self.logs = []
        self.test_passed = True

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")

        self.logs.append((timestamp, str(message)))

        print(f"[{timestamp}] {message}")

    def mark_failed(self):
        self.test_passed = False

    def generate_html(self):
        self.output_dir.mkdir(parents=True, exist_ok=True)

        status = "PASSED" if self.test_passed else "FAILED"

        color = "#16803c" if self.test_passed else "#c62828"

        rows = "\n".join(
            f"""
            <tr>
                <td class="time">{escape(timestamp)}</td>
                <td class="event">{escape(message)}</td>
            </tr>
            """
            for timestamp, message in self.logs
        )

        if not rows:
            rows = """
            <tr>
                <td colspan="2" class="empty">
                    Nenhum evento registrado.
                </td>
            </tr>
            """

        html = f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{escape(self.test_name)}</title>

    <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            background: #ffffff;
            color: #222222;
            margin: 24px 32px;
            font-size: 13px;
        }}

        h1 {{
            font-size: 25px;
            font-weight: 600;
            margin: 0 0 16px 0;
        }}

        .status {{
            font-size: 12px;
            margin-bottom: 12px;
        }}

        .status strong {{
            color: {color};
            font-weight: bold;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            table-layout: fixed;
            font-size: 13px;
        }}

        th, td {{
            border: 1px solid #dddddd;
            padding: 6px 8px;
            text-align: left;
            line-height: 1.35;
            vertical-align: middle;
        }}

        th {{
            background: #f2f2f2;
            font-weight: 600;
        }}

        th:first-child,
        td:first-child {{
            width: 12%;
            white-space: nowrap;
        }}

        th:last-child,
        td:last-child {{
            width: 88%;
            overflow-wrap: anywhere;
        }}

        tbody tr:hover {{
            background: #f8f8f8;
        }}

        .empty {{
            text-align: center;
            color: #888888;
            padding: 14px;
        }}

        @media (max-width: 600px) {{

            body {{
                margin: 14px;
            }}

            h1 {{
                font-size: 21px;
            }}

            table {{
                font-size: 12px;
            }}

            th, td {{
                padding: 5px;
            }}

            th:first-child,
            td:first-child {{
                width: 24%;
            }}

            th:last-child,
            td:last-child {{
                width: 76%;
            }}

        }}

    </style>

</head>

<body>

    <h1>{escape(self.test_name)}</h1>

    <p class="status">
        Status:
        <strong>{status}</strong>
    </p>

    <table>

        <thead>
            <tr>
                <th>Horário</th>
                <th>Evento</th>
            </tr>
        </thead>

        <tbody>
            {rows}
        </tbody>

    </table>

</body>

</html>
"""

        safe_name = "".join(
            char if char.isalnum() or char in " -_." else "_"
            for char in self.test_name
        )

        output = self.output_dir / f"{safe_name}.html"

        output.write_text(html, encoding="utf-8")

        return output
