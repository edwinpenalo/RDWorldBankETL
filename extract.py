import requests  
from bs4 import BeautifulSoup


url = "https://data.worldbank.org/country/dominican-republic"
response = requests.get(url)
print(response.status_code)
soup = BeautifulSoup(response.content, 'html.parser')


#vamo a ve' que hay aquí
soup = BeautifulSoup(response.content, 'html.parser')

elements = soup.find_all('div', class_='indicator-item__inner')


for element in elements:
    print(element.get_text(strip=True))  # Seguimos viendo que hay 