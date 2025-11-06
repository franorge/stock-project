from urllib.request import urlopen
from bs4 import BeautifulSoup
import pandas as pd

def fetch_samsung_financials():
    url = "http://comp.fnguide.com/SVO2/ASP/SVD_Finance.asp?pGB=1&gicode=A005930"
    html = urlopen(url).read()
    soup = BeautifulSoup(html, 'html.parser')

    table = soup.find("table", {"class": "us_table_ty1 h_fix zigbg_no"})
    rows = table.find_all('tr')

    data = []
    for row in rows:
        cols = row.find_all(['th', 'td'])
        cols_text = [ele.get_text(strip=True) for ele in cols]
        data.append(cols_text)
    
    df = pd.DataFrame(data[1:], columns=data[0])  # 첫 행을 컬럼명으로 설정
    return df

if __name__ == "__main__":
    df_financials = fetch_samsung_financials()
    df_financials.to_excel("samsung_financials.xlsx", index=False)
    print("데이터가 'samsung_financials.xlsx' 파일로 저장되었습니다.")