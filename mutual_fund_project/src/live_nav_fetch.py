import requests
import pandas as pd
import os

os.makedirs("../data/raw",exist_ok=True)

def fetch_nav(amfi_code,scheme_name):
	url=f"https://api.mfapi.in/mf/{amfi_code}"

	try:

		response = requests.get(url)
		data = response.json()

		df=pd.DataFrame(data['data'])

		file_path=f"../data/raw/{scheme_name}_nav.csv"
		df.to_csv(file_path,index=False)

		print(f"Saved:{scheme_name}")
	
	except Exception as e:
		print(f"Error fetching {scheme_name}:{e}")

if __name__ == "__main__":
	schemes = {
		"hdfc_top100":"125497",
		"sbi_bluechip":"119551",
		"icici_bluechip":"120503",
		"nippon_largecap":"118632",
		"axis_bluechip":"119092",
		"kotak_bluechip":"120841"
	}

for name,code in schemes.items():
	fetch_nav(code,name)
 
