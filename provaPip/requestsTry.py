import requests

def main():
	r = requests.get('https://httpbin.org/basic-auth/user/pass', auth=('user', 'pass'))
	r.status_code

main()


