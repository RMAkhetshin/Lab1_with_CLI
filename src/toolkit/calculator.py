from enum import Enum
from constants import (
    SYMBOL_TO_OPERATION,
    SYMBOL_TO_UNARY_OPERATION,
    SYMBOL_TO_PAREN,
    OPERATIONS,
)


class State(Enum):
    START = 'START'
    NUMBER = 'NUMBER'
    FLOAT_NUMBER = 'FLOAT_NUMBER'
    OPERATION = 'OPERATION'


class Stack :
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def is_empty(self):
        return (self.items == [])


class Tokenizer:
    def __init__(
        self,
        symbol_to_operation: dict[str, str],
        symbol_to_unary_operation: dict[str, str],
        symbol_to_paren: dict[str, str],
        operations: dict[str, callable],
    ):
        self.symbol_to_operation = symbol_to_operation
        self.symbol_to_unary_operation = symbol_to_unary_operation
        self.symbol_to_paren = symbol_to_paren
        self.operations = operations

    def tokenize(self, expr: str) -> list[tuple[str, str]]:
        tokens = []
        current_token = ''

        state = State.START
        expected_state = State.NUMBER

        for char in expr:
            if state == State.START:
                if char.isdigit():
                    state = State.NUMBER
                    expected_state = State.OPERATION
                    current_token = char

                elif char in self.symbol_to_unary_operation and expected_state == State.NUMBER:
                    current_token = char
                    tokens.append(
                        ('OPERATION', self.symbol_to_unary_operation[current_token])
                    )
                    expected_state = State.NUMBER

                elif char in self.symbol_to_paren:
                    current_token = char
                    tokens.append(
                        (self.symbol_to_paren[current_token], self.symbol_to_paren[current_token])
                    )
                    expected_state = State.NUMBER

                elif char in self.symbol_to_operation:
                    state = State.OPERATION
                    expected_state = State.NUMBER
                    current_token = char

                elif char == ' ':
                    continue

                else:
                    raise Exception

            elif state in (State.NUMBER, State.FLOAT_NUMBER):
                if char.isdigit():
                    current_token += char

                elif char == '.':
                    if state == State.FLOAT_NUMBER:
                        raise Exception
                    current_token += char
                    state = State.FLOAT_NUMBER
                    expected_state = State.OPERATION

                elif char == ' ':
                    state = State.START
                    expected_state = State.OPERATION
                    tokens.append(('NUMBER', current_token))

                elif char in self.symbol_to_operation:
                    state = State.OPERATION
                    expected_state = State.NUMBER
                    tokens.append(('NUMBER', current_token))
                    current_token = char

                else:
                    raise Exception

            elif state == State.OPERATION:
                if char in self.symbol_to_operation:
                    current_token += char

                elif char == ' ':
                    state = State.START
                    expected_state = State.NUMBER
                    tokens.append(('OPERATION', current_token))

                elif char.isdigit():
                    state = State.NUMBER
                    expected_state = State.OPERATION
                    tokens.append(('OPERATION', current_token))
                    current_token = char

                else:
                    raise Exception

        if state == State.NUMBER:
            tokens.append(('NUMBER', float(current_token)))
        elif expected_state == State.OPERATION:
            ...
        else:
            # ожидается число
            raise Exception

        return tokens


class RpnAssembler:
    def assemble(self, tokens: list[tuple[str, str]]) -> list[tuple[str, str]]:
        ...


class RpnEvaluator:
    def evaluate(self, assembled_elements: list[tuple[str, str]]) -> float:
        ...


class Calculator:
    tokenizer = Tokenizer(...)
    rpn_assembler = RpnAssembler(...)
    rpn_evaluator = RpnEvaluator(...)

    def calculate(self, tokenizer: Tokenizer, rpn_assembler: RpnAssembler, rpn_evaluator: RpnEvaluator, expr: str):
        tokens = tokenizer.tokenize(expr)
        rpn = rpn_assembler.assemble(tokens)
        result = rpn_evaluator.evaluate(rpn)

        return result

class Calculator:
    def __init__(
        self,
        symbol_to_operation=SYMBOL_TO_OPERATION,
        symbol_to_unary_operation=SYMBOL_TO_UNARY_OPERATION,
        symbol_to_paren=SYMBOL_TO_PAREN,
        operations=OPERATIONS,
    ):
        self.tokenizer = Tokenizer(
            symbol_to_operation,
            symbol_to_unary_operation,
            symbol_to_paren,
            operations,
        )
        self.rpn_assembler = RpnAssembler(operations)      # если нужны operations
        self.rpn_evaluator = RpnEvaluator(operations)      # если нужны operations

    def calculate(self, expr: str) -> float:
        tokens = self.tokenizer.tokenize(expr)
        rpn = self.rpn_assembler.assemble(tokens)
        return self.rpn_evaluator.evaluate(rpn)
