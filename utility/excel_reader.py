from openpyxl.reader.excel import load_workbook


def get_all_test_cases(path):
    wb = load_workbook(path)

    test_cases = {}# {"tc_001":[{Execute:'Y', "Keyword":OPEN, "Locator":None, "Value":url}], "tc_002":[]}
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        steps = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            execute = str(row[0]).strip()
            if execute.upper() != "Y":
                continue
            steps.append({"keyword":row[1],
                         "locator":row[2],
                         "value": row[3]})
        test_cases[sheet_name] = steps
    return test_cases
