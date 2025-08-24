import json
from pprint import pprint

from config import INDEX_NAME_DEFAULT, INDEX_NAME_N_GRAM, INDEX_NAME_RAW
from elasticsearch import Elasticsearch
from utils import get_es_client


def main():
    es = get_es_client()
    print(f"Creating index: {INDEX_NAME_DEFAULT}")
    es.indices.delete(index=INDEX_NAME_DEFAULT, ignore_unavailable=True)
    es.indices.create(index=INDEX_NAME_DEFAULT)
    print(f"Index {INDEX_NAME_DEFAULT} created.")

    print(f"Creating index: {INDEX_NAME_N_GRAM}")
    es.indices.delete(index=INDEX_NAME_N_GRAM, ignore_unavailable=True)
    es.indices.create(
        index=INDEX_NAME_N_GRAM,
        body={
            "settings": {
                "analysis": {
                    "analyzer": {
                        "ngram_analyzer": {
                            "tokenizer": "ngram_tokenizer",
                            "filter": ["lowercase"],
                        }
                    },
                    "tokenizer": {
                        "ngram_tokenizer": {
                            "type": "edge_ngram",
                            "min_gram": 2,
                            "max_gram": 10,
                            "token_chars": ["letter", "digit"],
                        }
                    },
                }
            },
            "mappings": {
                "properties": {
                    "title": {"type": "text", "analyzer": "ngram_analyzer"},
                    "explanation": {"type": "text", "analyzer": "ngram_analyzer"},
                }
            },
        },
    )
    print(f"Index {INDEX_NAME_N_GRAM} created.")

    print(f"Reindexing from {INDEX_NAME_RAW} to {INDEX_NAME_DEFAULT}")
    es.reindex(body={"source": {"index": INDEX_NAME_RAW}, "dest": {"index": INDEX_NAME_DEFAULT}}, wait_for_completion=True, request_timeout=300)
    print(f"Reindexing to {INDEX_NAME_DEFAULT} complete.")

    print(f"Reindexing from {INDEX_NAME_RAW} to {INDEX_NAME_N_GRAM}")
    es.reindex(body={"source": {"index": INDEX_NAME_RAW}, "dest": {"index": INDEX_NAME_N_GRAM}}, wait_for_completion=True, request_timeout=300)
    print(f"Reindexing to {INDEX_NAME_N_GRAM} complete.")

    pprint(f"Successfully created and populated '{INDEX_NAME_DEFAULT}' and '{INDEX_NAME_N_GRAM}' indices.")


if __name__ == "__main__":
    main()
