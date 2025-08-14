from bs4 import BeautifulSoup
import requests
import pandas as pd

all_driver_stats = []

url = 'https://www.formula1.com/en/drivers'

page = requests.get(url)

soup = BeautifulSoup(page.content, 'html.parser')

items = soup.find_all('a', attrs={'data-f1rd-a7s-click':'driver_card_click'})
for item in items:
    driver_name = item['href'].replace('/en/drivers/', '').replace('-', ' ').title()
    driver_url = url + (item['href'].replace('/en/drivers', ''))
    driver_soup = BeautifulSoup(requests.get(driver_url).content, 'html.parser')
    stat_table = driver_soup.find('dl', attrs={'class': 'DataGrid-module_dataGrid__Zk5Y8 DataGrid-module_rows__gGjK4'})
    stat_name_column = stat_table.find_all('dt')
    stat_number_column = stat_table.find_all('dd')

    misc = driver_soup.find_all('p', attr={'class': 'typography-module_body-xs-semibold__Fyfwn typography-module_lg_body-s-compact-semibold__cpAmk'})
    print(misc)

    driver_stats = {'Driver Name': driver_name,}

    for name, number in zip(stat_name_column, stat_number_column):
        driver_stats[name.text.strip()] = number.text.strip()


    all_driver_stats.append(driver_stats)


df = pd.DataFrame.from_records(all_driver_stats, index=None)
df.to_csv('driver_stats.csv', index=False)
