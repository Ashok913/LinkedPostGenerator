import json
from llm_helper import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser


def count_lines(text):
    return len(text.strip().splitlines())


def extract_metadata(post):
    template = """
    Analyze the LinkedIn post below.

    Extract:
    - language
    - tags (2 to 3 relevant technical or professional tags)

    Rules:
    - Tags must be relevant to the content
    - Do NOT use generic tags like Motivation or Mental Health

    Post:
    {post}

    Return ONLY valid JSON.
    """

    parser = JsonOutputParser()

    prompt = PromptTemplate(
        template=template,
        input_variables=["post"]
    )

    chain = prompt | llm | parser

    response = chain.invoke({"post": post})

    return response


def process_posts(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        posts = json.load(f)

    processed_posts = []

    for post in posts:
        metadata = extract_metadata(post["text"])

        processed_posts.append({
            "text": post["text"],
            "engagement": post.get("engagement", 0),
            "line_count": count_lines(post["text"]),
            "language": metadata["language"],
            "tags": metadata["tags"]
        })

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(processed_posts, f, indent=2)


if __name__ == "__main__":
    process_posts(
        "data/raw_posts.json",
        "data/processed_posts.json"
    )

