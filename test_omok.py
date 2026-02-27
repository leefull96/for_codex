import unittest

from omok import BLACK, WHITE, OmokGame, parse_move


class OmokGameTests(unittest.TestCase):
    def test_horizontal_win(self):
        game = OmokGame()

        # B stones at row 7: col 3-7 with W interleaving elsewhere
        moves = [
            (7, 3),
            (0, 0),
            (7, 4),
            (0, 1),
            (7, 5),
            (0, 2),
            (7, 6),
            (0, 3),
        ]
        for row, col in moves:
            self.assertFalse(game.place_stone(row, col))

        self.assertEqual(game.current_player, BLACK)
        self.assertTrue(game.place_stone(7, 7))
        self.assertEqual(game.winner, BLACK)

    def test_vertical_win(self):
        game = OmokGame()
        moves = [
            (1, 1),
            (0, 0),
            (2, 1),
            (0, 1),
            (3, 1),
            (0, 2),
            (4, 1),
            (0, 3),
        ]
        for row, col in moves:
            self.assertFalse(game.place_stone(row, col))

        self.assertTrue(game.place_stone(5, 1))
        self.assertEqual(game.winner, BLACK)

    def test_diagonal_win(self):
        game = OmokGame()
        moves = [
            (1, 1),
            (0, 0),
            (2, 2),
            (0, 1),
            (3, 3),
            (0, 2),
            (4, 4),
            (0, 3),
        ]
        for row, col in moves:
            self.assertFalse(game.place_stone(row, col))

        self.assertTrue(game.place_stone(5, 5))
        self.assertEqual(game.winner, BLACK)

    def test_parse_move(self):
        self.assertEqual(parse_move("7 8"), (7, 8))
        with self.assertRaises(ValueError):
            parse_move("7")

    def test_invalid_occupied(self):
        game = OmokGame()
        game.place_stone(0, 0)
        with self.assertRaises(ValueError):
            game.place_stone(0, 0)

    def test_turn_switch(self):
        game = OmokGame()
        game.place_stone(0, 0)
        self.assertEqual(game.current_player, WHITE)


if __name__ == "__main__":
    unittest.main()
