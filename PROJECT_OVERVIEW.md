# Follow one question through the program

Start with `python -m app.demo` and ask “How many mice are in stock and what is the warranty?”

1. **Read the question.** The assistant converts capital letters to lowercase and removes common punctuation.
2. **Find the product.** A Python dictionary links “mice” with “Wireless Mouse”. A loop looks for one matching product. It asks for clarification when it cannot identify a single product.
3. **Read the quantity.** In the demo the product is a Python object with 20 units. In the full app the latest product list comes from MySQL each time option 7 is selected.
4. **Retrieve the policy.** The word “warranty” matches the warranty topic. Python reads [warranty.txt](policies/warranty.txt). Each short file is one passage.
5. **Show evidence.** The quantity has a database or demo label. The warranty has a filename.
6. **Optional generation.** Type `y` and paste the displayed prompt into ChatGPT. Compare its reply with the evidence.

## Questions to practise

**Why store stock separately from policy text?** Quantities change as staff edit products. The database supplies the current value. A saved policy file could contain an outdated quantity.

**How does retrieval work?** Python checks whole words and short phrases against dictionaries. It does not use embeddings. Try asking for “money back” and then a paraphrase that does not match.

**How does the AI change the database?** It cannot. The assistant receives product objects and text. Only the numbered inventory actions issue writes.

**Why use this design?** It is easy to trace for five sample products. Reading every product each time would become slow for a large catalogue. A later version could look up one indexed product ID.

**What counts as RAG here?** The program retrieves evidence and prepares a prompt. Generation happens only if someone sends that prompt to a model. Without that step, the result is a keyword lookup with sources.
