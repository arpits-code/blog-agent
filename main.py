import sys

from graph import run


def main():
    # topic from the command line, or a default one if none is given
    topic = " ".join(sys.argv[1:]).strip() or "What is a vector database?"

    print(f"Topic: {topic}")
    print("Running the agent, this can take 1 to 3 minutes...\n")

    result = run(topic)

    plan = result["plan"]

    print("Mode     :", result["mode"])
    print("Title    :", plan.blog_title)
    print("Sections :", len(result["sections"]))
    print("Sources  :", len(result["evidence"]))
    print("\nThe blog was saved in the 'blogs' folder.")
    print("\n----- FINAL BLOG (first 1500 characters) -----\n")
    print(result["final"][:1500])


if __name__ == "__main__":
    main()