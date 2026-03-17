
from app.graph import build_graph

if __name__ == "__main__":
    graph = build_graph()

    while True:
        user_input = input("Customer: ")
        result = graph.invoke({"query": user_input})
        print("\nAgent:", result["response"], "\n")
