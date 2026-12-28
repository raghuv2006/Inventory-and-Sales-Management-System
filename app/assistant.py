"""Read-only support. Python finds facts. The user can request a prompt for ChatGPT."""
from pathlib import Path

POLICIES = Path(__file__).resolve().parent.parent / "policies"
TOPICS = {
    "returns": ["return", "returns", "returning", "send back"],
    "warranty": ["warranty", "guarantee", "defects", "accidental damage"],
    "refunds": ["refund", "refunds", "money back"],
    "delivery": ["delivery", "shipping", "ship", "dispatch"],
}

# Also recognise the original sample names in existing databases.
ALIASES = {
    "wireless mouse": ["mouse", "mice", "wireless mice", "mouse inalámbrico"],
    "mechanical keyboard": ["keyboard", "keyboards", "teclado mecánico"],
    "24-inch monitor": ["monitor", "monitors", "monitor 24 pulgadas"],
    "16gb ram": ["ram", "memoria ram 16gb"],
    "1tb ssd": ["ssd", "ssd nvme 1tb"],
}


def clean(text):
    text = text.lower()
    for mark in "?!.,:;-":
        text = text.replace(mark, " ")
    return " ".join(text.split())


def mentions(question, phrases):
    # Spaces keep "ram" from matching a word like "program".
    for phrase in phrases:
        if " " + clean(phrase) + " " in " " + question + " ":
            return True
    return False


def matching_products(question, products):
    matches = []
    for product in products:
        names = [product.name]
        for title, alternatives in ALIASES.items():
            if product.name.lower() == title or product.name.lower() in alternatives:
                names = [title] + alternatives
                break
        if mentions(question, names):
            matches.append(product)
    return matches


def retrieve(question, products, source="MySQL"):
    query = clean(question)
    if mentions(query, ["delete", "remove", "update", "change stock", "place an order", "buy"]):
        return ["The assistant is read-only. No changes were made."]

    facts = []
    stock = mentions(query, ["stock", "available", "availability", "how many", "quantity", "left"])
    price = mentions(query, ["price", "cost", "how much", "prices"])
    if stock or price:
        matches = matching_products(query, products)
        if len(matches) != 1:
            facts.append("Please specify one exact product name from the product list.")
        else:
            item = matches[0]
            if stock:
                facts.append(f"[{source}] {item.name} stock = {item.stock} units.")
            if price:
                facts.append(f"[{source}] {item.name} price = {item.price:.2f}.")

    for topic, keywords in TOPICS.items():
        if mentions(query, keywords):
            path = POLICIES / (topic + ".txt")
            policy = path.read_text(encoding="utf-8").strip()
            facts.append(f"[{path.name}] {policy}")

    if not facts:
        return ["No matching information. Ask about stock, price, returns, warranty, refunds or delivery."]
    return facts


def make_prompt(question, facts):
    return (
        "Write a short customer support reply using only the facts below. "
        "Cite the bracketed sources. Keep quantities unchanged. "
        "Say what is unknown. Do not claim to have performed any action.\n"
        "Question: " + question + "\nFacts:\n" + "\n".join(facts)
    )


def ask(products, source="MySQL"):
    question = input("Ask about a product or a store policy: ").strip()
    facts = retrieve(question, products, source)
    for fact in facts:
        print(fact)
    if any(fact.startswith("[") for fact in facts):
        if input("Show a prompt to copy into ChatGPT? (y/N) ").strip().lower() == "y":
            print("\nCopy only demo information. Nothing is sent automatically.")
            print(make_prompt(question, facts))
