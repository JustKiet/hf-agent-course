from functions.search import search

def test_search():
    query = "What is the capital of France?"
    result = search(query)
    print(result)

test_search()