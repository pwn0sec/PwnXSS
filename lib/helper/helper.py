'''
XSSCon - 2019/2020
This project was created by menkrep1337 with 407Aex team. 
Copyright under the MIT license
'''
import requests, json, ast
##### Warna ####### 
N = '\033[0m'
W = '\033[1;37m' 
B = '\033[1;34m' 
M = '\033[1;35m' 
R = '\033[1;31m' 
G = '\033[1;32m' 
Y = '\033[1;33m' 
C = '\033[1;36m' 
##### Styling ######
underline = "\033[4m"
##### Default ######
agent = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'} 
line="—————————————————" 
TIMEOUT = 15
#####################
def parse_dict(value,name):
	"""Accept a dict, a JSON string or a Python dict literal (e.g. {'ID':'1'})."""
	if value is None or value == "":
		return {}
	if isinstance(value,dict):
		return value
	try:
		parsed=json.loads(value)
	except ValueError:
		try:
			parsed=ast.literal_eval(value)
		except (ValueError,SyntaxError):
			raise ValueError("Invalid "+name+" value, expected a dict like {'key':'value'}: "+str(value))
	if not isinstance(parsed,dict):
		raise ValueError("Invalid "+name+" value, expected a dict like {'key':'value'}: "+str(value))
	return parsed

def session(proxies,headers,cookie):
	r=requests.Session()
	r.proxies=parse_dict(proxies,"proxy")
	if isinstance(headers,dict):
		r.headers.update(headers)
	elif headers:
		r.headers.update({'User-Agent':str(headers)})
	r.cookies.update(parse_dict(cookie,"cookie"))
	r.verify=False
	return r

logo=G+"""██████╗ ██╗    ██╗███╗   ██╗██╗  ██╗███████╗███████╗
██╔══██╗██║    ██║████╗  ██║╚██╗██╔╝██╔════╝██╔════╝
██████╔╝██║ █╗ ██║██╔██╗ ██║ ╚███╔╝ ███████╗███████╗ %s
██╔═══╝ ██║███╗██║██║╚██╗██║ ██╔██╗ ╚════██║╚════██║ %s
██║     ╚███╔███╔╝██║ ╚████║██╔╝ ██╗███████║███████║
╚═╝      ╚══╝╚══╝ ╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚══════╝
<<<<<<< STARTING >>>>>>>
"""%(R+"{v0.5 Final}"+G,underline+C+"https://github.com/pwn0sec/PwnXSS"+N+G)
