import requests

url = "http://localhost:3000/ask"

prompt = "공정거래법상 담합의 정의를 알려줘."

params = {"prompt": prompt}


# 수정 후
response = requests.post(url, params=params)
print("상태 코드:", response.status_code)
print("서버 응답:", response.text)
