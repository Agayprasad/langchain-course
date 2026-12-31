from dotenv import load_dotenv

load_dotenv()
from langsmith import Client

Client().delete_project(project_name="Search Agent")
print("Deleted project successfuly")