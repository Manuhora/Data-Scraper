from bs4 import BeautifulSoup
import requests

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

    driver_stats = {'Driver Name': driver_name,}

    for name, number in zip(stat_name_column, stat_number_column):
        driver_stats[name.text.strip()] = number.text.strip()

    print(driver_stats)
