from pops.analyzer import Parser, Tokenizer


def test_analyzer_accepts_a_simple_game_definition():
    source = 'juego = "snake"'
    ast = Parser(Tokenizer(source).tokenize()).parse()

    assert ast == {"juego": "snake"}
