import os
import time
from pprint import pprint

from dotenv import load_dotenv
from elasticsearch import Elasticsearch

load_dotenv()


def get_es_client(max_retries: int = 1, sleep_time: int = 5) -> Elasticsearch:
    i = 0
    while i < max_retries:
        try:
            es = Elasticsearch(
                "http://localhost:9200",
                basic_auth=(
                    os.environ.get("ELASTIC_USER"),
                    os.environ.get("ELASTIC_PASSWORD"),
                ),
            )
            pprint("Connected to Elasticsearch!")
            return es
        except Exception:
            pprint("Could not connect to Elasticsearch, retrying...")
            time.sleep(sleep_time)
            i += 1
    raise ConnectionError("Failed to connect to Elasticsearch after multiple attempts.")


if __name__ == "__main__":
    es = get_es_client()
    pprint(es.info())
