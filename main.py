# Grader entrypoint for writing a specific text file.
import os

TEXT = "Whisk 1 cup flour, 1 tbsp cornstarch for crisp edges, 3/4 tsp baking powder, 3/4 cup buttermilk and 1 egg, rest 15 minutes, cook on medium cast iron with foaming butter, and flip when bubbles pop."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(f"{out_path} ({len(TEXT)} chars)")

if __name__ == "__main__":
    main()
