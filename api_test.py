import json
import pytest
import requests

with open('test_data.json', 'r') as f:
    data = json.load(f)

test_case_get = data.get("test_case_get")
test_case_put = data.get("test_case_put")
test_case_delete = data.get("test_case_delete")

YANDEX_BASE_URL = 'https://cloud-api.yandex.net/v1/disk/resources'
@pytest.mark.parametrize("case", test_case_get)
def test_get_file_info(case):
    session = requests.Session()
    session.headers.update({"Authorization": case["Authorization"]})
    params = {"path": case["path"]}
    status_code = int(case["status_code"])

    response = session.get(YANDEX_BASE_URL, params=params)

    assert response.status_code == status_code

@pytest.mark.parametrize("case", test_case_put)
def test_put_folder(case):
    session = requests.Session()
    session.headers.update({"Authorization": case["Authorization"]})
    params = {"path": case["path"]}
    status_code = int(case["status_code"])

    response = session.put(YANDEX_BASE_URL, params=params)
    assert response.status_code == status_code

@pytest.mark.parametrize("case", test_case_delete)
def test_delete_folder(case):
    session = requests.Session()
    session.headers.update({"Authorization": case["Authorization"]})
    params = {"path": case["path"]}
    status_code = int(case["status_code"])

    response = session.delete(YANDEX_BASE_URL, params=params)
    assert response.status_code == status_code
