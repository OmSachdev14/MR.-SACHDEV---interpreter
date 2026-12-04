from src.interpreter.environment import Environment
from src.exceptions import PySachdevRuntimeError
from src.lexer.tokens import LiteralTokenType, Token


# Helper to quickly construct dummy Token instances for testing
def make_token(lexeme: str) -> Token:
    return Token(
        token_type=LiteralTokenType.IDENTIFIER,
        lexeme=lexeme,
        literal=lexeme,
        line=1,
        column=1,
    )


def test_environment_all():
    print("--- Starting Environment Tests ---")

    # ---------------------------------------------------------
    # 1. Global Scope: Define & Get
    # ---------------------------------------------------------
    global_env = Environment()
    x_token = make_token("x")

    global_env.define(x_token, 10)

    assert global_env.get(x_token) == 10
    print("✓ Test 1 Passed: Global define & get")

    # ---------------------------------------------------------
    # 2. Global Scope: Assign
    # ---------------------------------------------------------
    global_env.assign(x_token, 20)

    assert global_env.get(x_token) == 20
    print("✓ Test 2 Passed: Global assign")

    # ---------------------------------------------------------
    # 3. Nested Scope: Parent Lookup
    # ---------------------------------------------------------
    local_env = Environment(enclosing=global_env)

    # Reads 'x' from parent (global_env)
    assert local_env.get(x_token) == 20
    print("✓ Test 3 Passed: Nested scope parent lookup")

    # ---------------------------------------------------------
    # 4. Shadowing (Local Scope overrides Global Scope)
    # ---------------------------------------------------------
    local_env.define(x_token, 99)

    # local_env has its own 'x' (99), global_env keeps 'x' (20)
    assert local_env.get(x_token) == 99
    assert global_env.get(x_token) == 20
    print("✓ Test 4 Passed: Variable shadowing")

    # ---------------------------------------------------------
    # 5. Static Scope: get_at, assign_at, ancestor
    # ---------------------------------------------------------
    # Distance 0 = local_env, Distance 1 = global_env
    assert local_env.get_at(0, x_token) == 99
    assert local_env.get_at(1, x_token) == 20

    # Modify global_env (distance 1) through local_env
    local_env.assign_at(1, x_token, 50)

    assert global_env.get(x_token) == 50
    print("✓ Test 5 Passed: Static distance get_at and assign_at")

    # ---------------------------------------------------------
    # 6. Error Handling: Undefined Variable
    # ---------------------------------------------------------
    y_token = make_token("y")

    try:
        local_env.get(y_token)
        assert False, "Expected PySachdevRuntimeError was not raised"
    except PySachdevRuntimeError:
        print("✓ Test 6 Passed: PySachdevRuntimeError raised for undefined variable")

    print("\n🎉 ALL ENVIRONMENT TESTS PASSED!")


if __name__ == "__main__":
    test_environment_all()