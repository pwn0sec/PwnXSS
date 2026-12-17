import requests
from lib.helper.Log import *
from lib.helper.helper import *
from lib.core import *
from bs4 import BeautifulSoup
from urllib.parse import urljoin,urlparse,urldefrag

class crawler:
	
	visited=set()
	
	@classmethod
	def getLinks(self,base,proxy,headers,cookie):

		lst=[]
	
		try:
			conn=session(proxy,headers,cookie)
			text=conn.get(base,timeout=TIMEOUT).text
		except (requests.exceptions.RequestException,ValueError) as e:
			Log.high("Internal error: "+str(e))
			return lst
		isi=BeautifulSoup(text,"html.parser")
		host=urlparse(base).netloc
		self.visited.add(urldefrag(base)[0])
		
		for obj in isi.find_all("a",href=True):
			url=obj["href"].strip()
			
			if url == "" or url.lower().startswith(SKIP_SCHEMES):
				continue
			
			full=urldefrag(urljoin(base,url))[0]
			parsed=urlparse(full)
			
			# Only http(s) links on the same host
			if parsed.scheme not in ("http","https") or parsed.netloc != host:
				continue
			
			if full in self.visited:
				continue
			
			lst.append(full)
			self.visited.add(full)
			
		return lst

	@classmethod
	def crawl(self,base,depth,proxy,headers,level,method,cookie):

		urls=self.getLinks(base,proxy,headers,cookie)
		
		for url in urls:
			core.main(url,proxy,headers,level,cookie,method)
			if depth > 0:
				self.crawl(url,depth-1,proxy,headers,level,method,cookie)
