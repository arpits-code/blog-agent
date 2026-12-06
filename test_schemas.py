from schemas import Task, Plan, RouterDecision

task = Task(
    id=1,
    title="What is LangGraph",
    goal="Understand what LangGraph is and why it is used.",
    bullets=["Definition", "Nodes and edges", "State"],
    target_words=200,
)

plan = Plan(
    blog_title="LangGraph for Beginners",
    audience="Students",
    tone="Simple",
    tasks=[task],
)

print(plan)
print(RouterDecision(needs_research=False, mode="closed_book"))