def decide_follow_up(question_text: str, transcript: str) -> tuple[str, str]:
    t = (transcript or "").lower()

    # heuristique V1 (rapide). On remplacera par LLM ensuite.
    lacks_example = all(k not in t for k in ["par exemple", "exemple", "j'ai", "nous avons", "projet"])
    too_short = len(t.split()) < 20

    if too_short or lacks_example:
        return (
            "FOLLOW_UP",
            "Merci. Je vais vous relancer : donnez un exemple concret en 30 secondes, avec ce que vous avez fait et le résultat."
        )

    return ("NEXT_QUESTION", "Très bien. Passons à la question suivante.")
