from requests import get
import argparse
from sys import argv
from urllib.parse import urljoin


def	save_img(visited, org): 
	for item in visited:
		item = urljoin(org, item)
		parts = item.split('/')
		response = get(item)
		data = response.content
		with open(parts[-1], 'wb') as f:
			f.write(data)
		print(item)

def search_html_for_img(visited, html, url):
	start = 0
	index = html.find('src="', start)
	while index != -1:
		end = html.find('"', index + 5)
		url = html[index + 5:end]
		if '.jpg' in url or '.jpeg' in url or '.png' in url or '.gif' in url or '.bmp' in url:
			visited.add(url)
		start = end
		index = html.find('src="', start)

def search_html_for_links(links, html, url, org):
	start = 0
	index = html.find('a href="', start)
	while index != -1:
		end = html.find('"', index + 8)
		url = html[index + 8:end]
		if org in url or url.startswith('/'):
			links.add(url)
		start = end
		index = html.find('a href="', start)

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

search_html_for_img(visited, html, 0)
search_html_for_links(links, html, 0, url)
save_img(visited, url)

