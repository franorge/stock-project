from forex_python.converter import CurrencyRates
from datetime import datetime, timedelta

def get_monthly_rates(base_currency, target_currency, days=30):
    c = CurrencyRates()
    today = datetime.today()
    rates = []
    
    for i in range(days):
        date = today - timedelta(days=i)
        try:
            rate = c.get_rate(base_currency, target_currency, date)
        except Exception:
            rate = None  # 해당 날짜에 환율 데이터가 없을 경우 None 처리
        rates.append((date.strftime('%Y-%m-%d'), rate))
    
    rates.reverse()  # 날짜 오름차순 정렬
    return rates

# 예시 출력
monthly_rates = get_monthly_rates('USD', 'KRW', days=30)
for date, rate in monthly_rates:
    print(f"{date}: {rate}")