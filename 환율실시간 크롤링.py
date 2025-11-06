# forex-python 라이브러리 설치
# 터미널에서 아래 명령어 실행
# pip install forex-python

from forex_python.converter import CurrencyRates

c = CurrencyRates()
rate = c.get_rate('USD', 'KRW')

print("현재 미국 달러(USD)의 한국 원(KRW) 환율:", rate)