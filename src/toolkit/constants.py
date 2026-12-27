SYMBOL_TO_OPERATION = {
    "+": "ADD",
    "-": "SUBTRACT",
    "*": "MULTIPLY",
    "/": "DIVIDE",
    "//": "FLOOR_DIVIDE",
    "%": "MODULO",
    "**": "POWER",
}

SYMBOL_TO_UNARY_OPERATION = {
    "+": "POSITIVE",
    "-": "NEGATIVE"
}

SYMBOL_TO_PAREN = {
    "(": "LEFT_PAREN",
    ")": "RIGHT_PAREN"
}

OPERATIONS = {
    "ADD": {
        "arity": 2,
        "priority": 1,
        "associativity": "LEFT",
    },
    "SUBTRACT": {
        "arity": 2,
        "priority": 1,
        "associativity": "LEFT",
    },
    "MULTIPLY": {
        "arity": 2,
        "priority": 2,
        "associativity": "LEFT",
    },
    "DIVIDE": {
        "arity": 2,
        "priority": 2,
        "associativity": "LEFT",
    },
    "FLOOR_DIVIDE": {
        "arity": 2,
        "priority": 2,
        "associativity": "LEFT",
    },
    "MODULO": {
        "arity": 2,
        "priority": 2,
        "associativity": "LEFT",
    },
    "POWER": {
        "arity": 2,
        "priority": 4,
        "associativity": "RIGHT",
    },
    "NEGATE": {
        "arity": 1,
        "priority": 3,
        "associativity": "RIGHT",
    },
    "POSITIVE": {
        "arity": 1,
        "priority": 3,
        "associativity": "RIGHT",
    },
}