
import requests
import json

url = "https://literal.club/graphql/"

query = """
query {
    searchBookV2(query: "Sapiens") {
        id
        title
        slug
        authors {
            name
        }
    }
}
"""

response = requests.post(
    url,
    json={"query": query},
    timeout=20
)

print("Status Code:", response.status_code)
print(json.dumps(response.json(), indent=2))
