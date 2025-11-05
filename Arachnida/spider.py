from requests import get
import argparse
from sys import argv
from urllib.parse import urljoin
from bs4 import BeautifulSoup

def save_img(visited, org, path): 
	from pathlib import Path
	if not path.endswith('/'):
		path = path + '/'
	Path(path).mkdir(parents=True, exist_ok=True)
	
	for item in visited:
		full_url = urljoin(org, item)
		parts = full_url.split('/')
		filename = parts[-1]
		if '?' in filename:
			filename = filename.split('?')[0]
		if not filename or not filename.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
			continue
		try:
			response = get(full_url)
			data = response.content
			filepath = path + filename
			with open(filepath, 'wb') as f:
				f.write(data)
			print(f"Saved: {filepath}")
		except Exception as e:
			print(f"Error saving {filename}: {e}")

def search_html_for_img(visited, html):
	soup = BeautifulSoup(html, 'html.parser')
	images = soup.find_all('img')
	for item in images:
		url = item.get('src')
		if url.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
			visited.add(url)

def search_html_for_links(html, org, visited, lvl):
	if (lvl == 0):
		return 
	soup = BeautifulSoup(html, 'html.parser')
	all = soup.find_all('a')
	for link in all:
		href = link.get('href')
		if not href:
			continue
		full = urljoin(org, href)
		if full in visited:
			continue
		visited.add(full)
		try:
			resp = get(full)
			nhtml = resp.text
			search_html_for_img(visited, nhtml)
			search_html_for_links(nhtml, org, visited, lvl - 1)
		except Exception as e:
			print(f"  -> Error: {e}")

visited = set()
level = 0
parser = argparse.ArgumentParser()
parser.add_argument('url')
parser.add_argument('-p', '--path', default='./data/')
parser.add_argument('-r', '--recursion', action='store_true')
parser.add_argument('-l', '--level', type = int, default=5)

arguments = parser.parse_args()
path = arguments.path
recurse = arguments.recursion
lvl = arguments.level
url = arguments.url

if '-l' in argv and not recurse:
	exit(1)
html = get(url).text
search_html_for_img(visited, html)
if recurse:
	search_html_for_links(html, url, visited, lvl)
save_img(visited, url, path)