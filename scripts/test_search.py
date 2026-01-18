from app.search.simple_search import search

if __name__ == "__main__":
    results = search("months")

    for r in results:
        print("\n📄", r["name"])
        print("Type:", r["type"])
        print("Summary:", r["summary"][:200])
