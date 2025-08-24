# Elasticsearch APOD Search API

This project provides a FastAPI-based search API for NASA's Astronomy Picture of the Day (APOD) dataset. It leverages Elasticsearch to provide both traditional keyword-based search and modern semantic (vector-based) search capabilities.

## Features

*   **Regular Search**: Standard keyword search on the title and explanation fields.
*   **Semantic Search**: Searches for documents based on the meaning and context of the search query, not just keywords.
*   **Filtering**: Filter search results by year.
*   **NGram Tokenizer**: An alternative tokenizer for partial word matching.
*   **Health Check**: An endpoint to verify the application's and Elasticsearch's status.

## Setup

1.  **Install Dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure Environment**:

    Create a `.env` file in the root of the project and add your Elasticsearch credentials:

    ```
    ELASTIC_USER=your_username
    ELASTIC_PASSWORD=your_password
    ```

3.  **Index the Data**:

    Run the following scripts in order to download, process, and index the data into Elasticsearch:

    ```bash
    python3 index_raw_data.py
    python3 index_analyzed_data.py
    python3 index_embeded_data.py
    ```

4.  **Run the Application**:

    ```bash
    uvicorn main:app --reload
    ```

## API Endpoints

### Regular Search

Performs a traditional keyword-based search.

*   **Endpoint**: `/api/v1/regular_search/`
*   **Method**: `GET`
*   **Parameters**:
    *   `search_query` (str): The search term.
    *   `year` (str, optional): Filter results by year.
    *   `skip` (int, optional): The number of results to skip for pagination.
    *   `limit` (int, optional): The maximum number of results to return.
*   **Example**:

    ```bash
    curl -X 'GET' 'http://127.0.0.1:8000/api/v1/regular_search/?search_query=mars'
    ```

### Semantic Search

Performs a search based on the semantic meaning of the query.

*   **Endpoint**: `/api/v1/semantic_search/`
*   **Method**: `GET`
*   **Parameters**:
    *   `search_query` (str): The search term.
    *   `year` (str, optional): Filter results by year.
    *   `skip` (int, optional): The number of results to skip for pagination.
    *   `limit` (int, optional): The maximum number of results to return.
*   **Example**:

    ```bash
    curl -X 'GET' 'http://127.0.0.1:8000/api/v1/semantic_search/?search_query=picture%20of%20space%20rock'
    ```
