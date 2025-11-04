from requests import get
import argparse
from sys import argv
from urllib.parse import urljoin
from bs4 import BeautifulSoup

def	save_img(visited, org): 
	for item in visited:
		item = urljoin(org, item)
		parts = item.split('/')
		response = get(item)
		data = response.content
		with open(parts[-1], 'wb') as f:
			f.write(data)
		print(item)

def search_html_for_img(visited, html):
	soup = BeautifulSoup(html, 'html.parser')
	images = soup.find_all('img')
	for item in images:
		url = item.get('src')
		if url.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
			visited.add(url)

def search_html_for_links(links, html, org, visited, lvl):
	if (lvl == -1):
		return 
	soup = BeautifulSoup(html, 'html.parser')
	all = soup.find_all('a')
	for link in all:
		href = link.get('href')
		full = urljoin(org, href)
		if full in visited:
			continue
		visited.add(full)
		links.add(href)
		try:
			resp = get(full)
			nhtml = resp.text
			search_html_for_img(visited, nhtml)
			search_html_for_links(links, nhtml, org, visited, lvl - 1)
		except:
			pass 

visited = set()
level = 0
links = set()
parser = argparse.ArgumentParser()
parser.add_argument('url')
parser.add_argument('-p', '--path', default='./data/')
parser.add_argument('-r', '--recursion', action='store_true')
parser.add_argument('-l', '--level', type = int, default=2)

arguments = parser.parse_args()
path = arguments.path
recurse = arguments.recursion
lvl = arguments.level
url = arguments.url

if '-l' in argv and not recurse:
	exit(1)
html = get(url).text

search_html_for_links(links, html, url, visited, 0)
search_html_for_img(visited, html)
save_img(visited, url)