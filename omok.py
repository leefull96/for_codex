from __future__ import annotations

from dataclasses import dataclass

BOARD_SIZE = 15
EMPTY = "."
BLACK = "B"
WHITE = "W"


@dataclass
class OmokGame:
    size: int = BOARD_SIZE

    def __post_init__(self) -> None:
        self.board = [[EMPTY for _ in range(self.size)] for _ in range(self.size)]
        self.current_player = BLACK
        self.winner: str | None = None

    def place_stone(self, row: int, col: int) -> bool:
        if self.winner is not None:
            raise ValueError("게임이 이미 종료되었습니다.")
        if not (0 <= row < self.size and 0 <= col < self.size):
            raise ValueError("보드 범위를 벗어났습니다.")
        if self.board[row][col] != EMPTY:
            raise ValueError("이미 돌이 놓인 위치입니다.")

        self.board[row][col] = self.current_player

        if self._is_winning_move(row, col):
            self.winner = self.current_player
            return True

        self.current_player = WHITE if self.current_player == BLACK else BLACK
        return False

    def _is_winning_move(self, row: int, col: int) -> bool:
        player = self.board[row][col]
        directions = [
            (1, 0),
            (0, 1),
            (1, 1),
            (1, -1),
        ]

        for dr, dc in directions:
            count = 1
            count += self._count_direction(row, col, dr, dc, player)
            count += self._count_direction(row, col, -dr, -dc, player)
            if count >= 5:
                return True
        return False

    def _count_direction(self, row: int, col: int, dr: int, dc: int, player: str) -> int:
        count = 0
        r, c = row + dr, col + dc
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
            count += 1
            r += dr
            c += dc
        return count

    def render(self) -> str:
        header = "   " + " ".join(f"{i:2}" for i in range(self.size))
        rows = [header]
        for i, row in enumerate(self.board):
            rows.append(f"{i:2} " + "  ".join(row))
        return "\n".join(rows)


def parse_move(raw: str) -> tuple[int, int]:
    parts = raw.strip().split()
    if len(parts) != 2:
        raise ValueError("입력 형식은 '행 열' 입니다. 예: 7 7")
    return int(parts[0]), int(parts[1])


def main() -> None:
    game = OmokGame()
    print("=== 오목 게임 (15x15) ===")
    print("입력 예시: 7 7")

    while game.winner is None:
        print("\n" + game.render())
        player_name = "흑(B)" if game.current_player == BLACK else "백(W)"

        try:
            raw = input(f"{player_name} 차례입니다. 좌표를 입력하세요: ")
            row, col = parse_move(raw)
            won = game.place_stone(row, col)
            if won:
                print("\n" + game.render())
                print(f"\n🎉 {player_name} 승리!")
                break
        except ValueError as exc:
            print(f"오류: {exc}")
        except KeyboardInterrupt:
            print("\n게임을 종료합니다.")
            break


if __name__ == "__main__":
    main()
