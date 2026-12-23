import socket, sys
def chart(sock_path: str, dry_run: bool = False) -> None:
    if dry_run:
        print(f"dry-run: {sock_path}")
        return
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
        s.connect(sock_path)
        for line in s.makefile():
            k, v = line.strip().split(":", 1)
            pct = max(0, min(100, int(v)))
            print(f"{k:<10} {'#' * (pct // 5)}")