import argparse
import json
import os
import time

from Requests import answer

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def _load_questions(path: str):
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("Eval file must be a list of questions")
    return data

def main():
    parser = argparse.ArgumentParser(description="Simple RAG evaluation runner")
    parser.add_argument(
        "--path",
        default=os.path.join(BASE_DIR, "data", "eval_questions.json"),
        help="Path to eval questions JSON"
    )
    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"Eval file not found: {args.path}")
        print("Create it or copy data/eval_questions.sample.json to data/eval_questions.json")
        return 1

    questions = _load_questions(args.path)
    total = len(questions)
    if total == 0:
        print("No questions found")
        return 1

    results = []
    for i, item in enumerate(questions, start=1):
        question = item.get("question")
        lang = item.get("lang", "ru")
        category = item.get("category")
        if not question:
            print(f"Skipping item {i}: missing question")
            continue

        start = time.time()
        response = answer(question, lang=lang, category=category)
        elapsed = time.time() - start

        has_sources = "Sources:" in response or "Sources：" in response
        has_url = "http://" in response or "https://" in response

        results.append({
            "question": question,
            "lang": lang,
            "category": category,
            "elapsed_s": round(elapsed, 2),
            "has_sources": has_sources,
            "has_url": has_url
        })

        print(f"[{i}/{total}] {lang} {question[:60]}... ({elapsed:.2f}s)")

    print("\nSummary")
    print(f"- Total: {len(results)}")
    print(f"- With Sources: {sum(1 for r in results if r['has_sources'])}")
    print(f"- With URL: {sum(1 for r in results if r['has_url'])}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
