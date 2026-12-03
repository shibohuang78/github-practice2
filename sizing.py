def position_size(signal: float, vol: float,
                  target_vol: float = 0.02,
                  cap: int = 1000) -> int:
    if vol <= 0:
        return 0

    signal = max(-1, min(1, signal))
    scale = min(1, target_vol / vol)

    return int(cap * signal * scale)
