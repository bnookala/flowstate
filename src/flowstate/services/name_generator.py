"""Name generator service for anonymous user names."""

import random

# Word lists for generating anonymous names
ADJECTIVES: list[str] = [
    "Swift",
    "Brave",
    "Clever",
    "Quiet",
    "Bold",
    "Gentle",
    "Fierce",
    "Wise",
    "Noble",
    "Keen",
    "Bright",
    "Calm",
    "Daring",
    "Eager",
    "Fair",
    "Grand",
    "Happy",
    "Jolly",
    "Kind",
    "Lively",
    "Merry",
    "Nimble",
    "Proud",
    "Quick",
    "Royal",
    "Silly",
    "Tender",
    "Unique",
    "Vivid",
    "Witty",
    "Young",
    "Zesty",
    "Agile",
    "Bashful",
    "Crafty",
    "Dapper",
    "Earnest",
    "Fluffy",
    "Gleeful",
    "Humble",
    "Icy",
    "Jaunty",
    "Lucky",
    "Mighty",
    "Neat",
    "Odd",
    "Peppy",
    "Quirky",
    "Rustic",
    "Snappy",
]

ANIMALS: list[str] = [
    "Penguin",
    "Otter",
    "Fox",
    "Owl",
    "Bear",
    "Wolf",
    "Hawk",
    "Eagle",
    "Deer",
    "Rabbit",
    "Badger",
    "Beaver",
    "Falcon",
    "Heron",
    "Jaguar",
    "Koala",
    "Lemur",
    "Moose",
    "Newt",
    "Panda",
    "Quail",
    "Raven",
    "Seal",
    "Tiger",
    "Viper",
    "Walrus",
    "Yak",
    "Zebra",
    "Alpaca",
    "Bison",
    "Crane",
    "Donkey",
    "Egret",
    "Finch",
    "Gecko",
    "Hippo",
    "Iguana",
    "Jackal",
    "Kitten",
    "Lizard",
    "Marmot",
    "Narwhal",
    "Osprey",
    "Parrot",
    "Quokka",
    "Raccoon",
    "Salmon",
    "Turtle",
    "Urchin",
    "Wombat",
]


def generate_name(
    existing_names: set[str] | None = None,
    seed: int | None = None,
) -> str:
    """Generate a unique anonymous name in format "Adjective Animal".

    Args:
        existing_names: Set of names already in use (for uniqueness check).
        seed: Random seed for deterministic generation (useful for testing).

    Returns:
        A unique name like "Swift Penguin".

    Raises:
        RuntimeError: If all name combinations are exhausted (very unlikely).
    """
    if existing_names is None:
        existing_names = set()

    rng = random.Random(seed)
    max_attempts = len(ADJECTIVES) * len(ANIMALS)

    for _ in range(max_attempts):
        adjective = rng.choice(ADJECTIVES)
        animal = rng.choice(ANIMALS)
        name = f"{adjective} {animal}"

        if name not in existing_names:
            return name

    raise RuntimeError("All name combinations exhausted")
