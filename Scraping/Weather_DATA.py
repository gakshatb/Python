import requests               # to get the webpage
from bs4 import BeautifulSoup # to parse the webpage
import pandas as pd
import re                     # regular expression operators
from datetime import datetime
from Location_ID import getlocid

if __name__ == '__main__':
    while True:
        test_city = input("Enter city: ").lower()
        if test_city == "exit":
            break
        locids = getlocid(test_city)
        for locid in locids:
            url = f'https://www.bbc.com/weather/{locid[1]}'
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            daily_high_values = soup.find_all('span', attrs={'class': 'wr-day-temperature__high-value'})
            daily_low_values = soup.find_all('span', attrs={'class': 'wr-day-temperature__low-value'})
            daily_summary = soup.find('div', attrs={'class': 'wr-day-summary'})
            daily_high_values_list = [daily_high_values[i].text.strip().split()[0] for i in range(len(daily_high_values))]
            daily_low_values_list = [daily_low_values[i].text.strip().split()[0] for i in range(len(daily_low_values))]
            daily_summary_list = re.findall('[a-zA-Z][^A-Z]*', daily_summary.text)  # split the string on uppercase
            datelist = pd.date_range(datetime.today(), periods=len(daily_high_values)).tolist()
            datelist = [datelist[i].date().strftime('%y-%m-%d') for i in range(len(datelist))]
            data = zip(datelist, daily_high_values_list, daily_low_values_list, daily_summary_list)
            df = pd.DataFrame(list(data), columns=['Date', 'High', 'Low', 'Summary'])
            location = soup.find('h1', attrs={'id': 'wr-location-name-id'}).text.strip()
            df.to_csv(f'{locid[0]}.csv', index=None)
            df.to_excel(f'{locid[0]}.xlsx', index=None)
            print(df)
        else:
            print("DATA NOT FOUND")