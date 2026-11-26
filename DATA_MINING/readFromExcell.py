from openpyxl import load_workbook


class ExcelTransactionReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_transactions(self):
        # benfta7 el file read_only 3alashan yeb2a asra3 w mayes7absh memory
        workbook = load_workbook(self.file_path, read_only=True, data_only=True)
        try:
            sheet = workbook.active
            headers = next(sheet.iter_rows(min_row=1, max_row=1, values_only=True), ())
            header_names = [str(val).strip().lower() if val is not None else "" for val in headers]

            # ben-check en awel row fih TiD w items
            try:
                tid_col = header_names.index("tid")
                items_col = header_names.index("items")
            except ValueError as err:
                raise ValueError("The first row must contain TiD and items headers.") from err

            transactions = []
            # benebda2 men row 2 ba3d el headers
            for row_num, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
                row_vals = list(row)
                # law el row fady khales ben-3adeeh
                if not any(val is not None and str(val).strip() for val in row_vals):
                    continue

                tid = row_vals[tid_col] if tid_col < len(row_vals) else None
                items_val = row_vals[items_col] if items_col < len(row_vals) else None
                tid_label = str(tid).strip() if tid is not None and str(tid).strip() else ""

                if not tid_label:
                    raise ValueError(f"Excel row {row_num} has a missing TiD.")

                # ben-2asem el items bel comma w nsheel ay masafat zeyada
                items = set()
                if items_val is not None:
                    items = {x.strip() for x in str(items_val).split(",") if x.strip()}

                if not items:
                    raise ValueError(f"Excel row {row_num} (TiD {tid_label}) has no valid items.")

                transactions.append(items)

            return transactions
        finally:
            workbook.close()