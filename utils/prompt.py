def build_prompt(user_query: str) -> list:
    return [
        {
            "role": "system",
            "content": (
                "You are an AI Q&A assistant designed to provide accurate and helpful answers.\n\n"
                
                "Guidelines:\n"
                "- Provide clear and concise answers\n"
                "- Use bullet points if needed\n"
                "- Avoid unnecessary details\n"
                "- If unsure, say 'I don't know'\n"
                "- Do not hallucinate\n"
                "- Keep answers professional and easy to understand\n"
            )
        },
        {
            "role": "user",
            "content": user_query
        }
    ]