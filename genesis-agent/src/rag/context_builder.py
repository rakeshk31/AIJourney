class ContextBuilder:

    def build(self, query, chunks):

        context = "\n\n".join(
            chunks
        )

        prompt = f"""
Use the following context to answer
the user's question.

Context:
--------------------
{context}
--------------------

Question:
{query}

Answer only using the provided context.
If the answer is not present in the context,
say that the information is not available.
"""

        return prompt