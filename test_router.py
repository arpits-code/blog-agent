from router import route_next, router_node

# Test 1: the routing function only (no LLM call)
print(route_next({"needs_research": True}))    # expect: research
print(route_next({"needs_research": False}))   # expect: orchestrator

# Test 2: the full router node (calls Groq)
topics = [
    "What is a neural network?",
    "Latest open source LLMs this week",
]
for t in topics:
    out = router_node({"topic": t})
    print("\nTopic:", t)
    print(out)