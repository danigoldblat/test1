# create_deck() -> list[dict]
# shuffle(deck:list[dict]) -> list[dict]
def create_card(rank:str,suite:str) -> dict:
    for i in range(1,10):
        return i==i


def compare_cards(p1_card:dict, p2_card:dict) -> str:
    if p1_card > p2_card:
        return "p1 card winer"
    if p1_card < p2_card:
        return "p2 card winer"
    if p1_card == p2_card:
        return "war"
    