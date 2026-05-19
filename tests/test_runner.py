import pytest

from keywords.keyword_executor import KeywordExecutor
from utility.excel_reader import (get_all_test_cases)

all_test = get_all_test_cases("C:\\Users\\sivan\\PycharmProjects\\KeyWordDriven_YouTubeWDEV\\test_data\\test_cases.xlsx")

@pytest.mark.parametrize(
    "sheet_name, steps",
    all_test.items(),
    ids=all_test.keys()
)
def test_keyword_execution(driver, sheet_name, steps):
    executor = KeywordExecutor(driver)
    for step in steps:
        executor.execute(keyword=step["keyword"],
                         locator=step["locator"],
                         value=step["value"])
