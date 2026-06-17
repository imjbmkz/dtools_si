import dtoolssi
from dtoolssi.subscribe.projects import SubscribeProjectsAPI
from dtoolssi import SubscribeProjectsAPI

# import pandas as pd
# from os import getenv
# from dotenv import load_dotenv

# # pd.set_option('display.max_columns', None)

# load_dotenv()
# DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
# DTOOLS_TEST_PROJECT_ID = getenv("DTOOLS_TEST_PROJECT_ID")

# client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
# # response = client.get_projects(include_imported=True, page_size=5, as_frame=True)
# response = client.get_project(project_id=DTOOLS_TEST_PROJECT_ID)

# df = pd.DataFrame([response.json()])

# print(df.head())