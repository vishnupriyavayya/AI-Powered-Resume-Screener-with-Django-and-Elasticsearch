from elasticsearch import Elasticsearch

es = Elasticsearch(
    "https://localhost:9200",
    basic_auth=("elastic", "wY5mIUu8H8FsVvodjMmc"),
    verify_certs=False
)


def index_resume(resume_id, name, skills, text):
    doc = {
        "name": name,
        "skills": skills,
        "content": text
    }

    es.index(index="resumes", id=resume_id, document=doc)
def search_resumes(query):
    body = {
        "query": {
            "multi_match": {
                "query": query,
                "fields": ["skills", "content", "name"]
            }
        }
    }

    response = es.search(index="resumes", body=body)
    return response["hits"]["hits"]
