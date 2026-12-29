import unittest
import main as game


class TestTicTacToe(unittest.TestCase):

    # Test Board Creation
    def test_create_board(self):
        board = game.create_board()
        self.assertEqual(len(board), 3)
        self.assertEqual(len(board[0]), 3)

    # Test Position Conversion
    def test_get_indices(self):
        self.assertEqual(game.get_indices(1), (0, 0))
        self.assertEqual(game.get_indices(5), (1, 1))
        self.assertEqual(game.get_indices(9), (2, 2))

    # Test Player Switching
    def test_switch_player(self):
        self.assertEqual(game.switch_player("X"), "O")
        self.assertEqual(game.switch_player("O"), "X")

    # Test Valid Move
    def test_valid_move(self):
        board = game.create_board()
        self.assertTrue(game.update_board(board, 1, 1, "X"))
        self.assertEqual(board[1][1], "X")

    # Test Occupied Position
    def test_occupied_position(self):
        board = game.create_board()
        board[1][1] = "X"
        self.assertFalse(game.update_board(board, 1, 1, "O"))
        self.assertEqual(board[1][1], "X")

    # Test Horizontal Winner
    def test_horizontal_win(self):
        board = [
            ["X", "X", "X"],
            ["4", "O", "6"],
            ["O", "8", "9"]
        ]
        self.assertTrue(game.check_winner(board, "X"))

    # Test Vertical Winner
    def test_vertical_win(self):
        board = [
            ["O", "X", "3"],
            ["O", "X", "6"],
            ["O", "8", "X"]
        ]
        self.assertTrue(game.check_winner(board, "O"))

    # Test Main Diagonal
    def test_main_diagonal(self):
        board = [
            ["X", "O", "3"],
            ["4", "X", "O"],
            ["7", "8", "X"]
        ]
        self.assertTrue(game.check_winner(board, "X"))

    # Test Opposite Diagonal
    def test_opposite_diagonal(self):
        board = [
            ["X", "2", "O"],
            ["4", "O", "X"],
            ["O", "X", "9"]
        ]
        self.assertTrue(game.check_winner(board, "O"))

    # Test No Winner on a Draw Board
    def test_draw(self):
        board = [
            ["X", "O", "X"],
            ["X", "O", "O"],
            ["O", "X", "X"]
        ]
        self.assertFalse(game.check_winner(board, "X"))
        self.assertFalse(game.check_winner(board, "O"))


if __name__ == "__main__":
    unittest.main()