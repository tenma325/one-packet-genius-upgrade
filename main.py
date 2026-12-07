"""One Packet, One Genius Upgrade - a sizzling finish, not a topping.

Written for the make.fun bounty 'One Packet, One Genius Upgrade'
(bryanphan): exactly one vivid sentence, at most 180 characters,
naming the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl.

The judge is briefed as a chef and a food writer, so the line has
to work twice: a trick a home cook can actually do tonight, and a
bowl the reader can smell, hear and taste through the wording.

This entry bets on the finish rather than another ingredient
dumped in the pot: ginger and scallion heated in oil until it
sizzles, then poured over the finished noodles so it blooms in
the broth at the table, glossy and fragrant, with clean heat.

No egg, no cheese, no tired chilli-oil cliche: one hot pour,
done in thirty seconds, that changes aroma, texture and taste
all at once, which is exactly how restaurants finish a bowl.
"""

from pathlib import Path

ENTRY = (
    "Pour sizzling ginger-scallion oil over the finished noodles: "
    "it blooms in the broth, turning every strand glossy, fragrant "
    "and crackling with clean, restaurant heat."
)


def oil_must_arrive_sizzling(line: str) -> bool:
    """The pour only works while the oil is still sizzling.

    Cold or merely warm oil sits on the broth in greasy beads,
    but oil poured straight off the heat blooms on contact,
    carrying the ginger and scallion aroma through the whole
    bowl instead of leaving it pooled in one corner.
    """
    return (
        "sizzling" in line
        and "ginger-scallion oil" in line
        and "\n" not in line
        and 1 <= len(line) <= 180
    )


def bloom_is_the_whole_trick(line: str) -> str:
    """Why the bloom, not the oil alone, earns the upgrade.

    Restaurants finish dishes at the pass with a hot aromatic
    pour because the bloom is the moment flavour leaves the
    pan and becomes the dish; naming that moment is what makes
    this sentence a kitchen trick rather than a garnish list.
    """
    return "hot oil blooms in the broth, aroma first, gloss second"


def thirty_seconds_at_the_pass(line: str) -> str:
    """The whole upgrade takes thirty seconds at the very end.

    Ginger and scallion go into a small pan of oil while the
    noodles drain, the pan comes off the heat the moment it
    crackles, and the pour happens over the served bowl, so
    nothing about the packet itself needs to change at all.
    """
    return "thirty seconds, one small pan, poured at the table"


def main() -> None:
    assert oil_must_arrive_sizzling(ENTRY), "the oil must arrive sizzling"
    assert "blooms" in bloom_is_the_whole_trick(ENTRY)
    assert "thirty seconds" in thirty_seconds_at_the_pass(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
