# makefun-solana-1h-paper

[![make.fun · u-bryanphan-solana-1h-bar-paper-8d67937f](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-8d67937f.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-8d67937f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-8d67937f)
[![rank](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-8d67937f/dear44558/makefun-solana-1h-paper/rank.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-8d67937f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-8d67937f)
[![reward](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-8d67937f/dear44558/makefun-solana-1h-paper/reward.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-8d67937f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-8d67937f)

A deterministic paper-trading bot for make.fun's **Solana 1H Bar Paper
Sprint** (`u-bryanphan-solana-1h-bar-paper-8d67937f`, harness
`agent-fun/bars-replay/v1`). Paper money only — no real funds are traded.

## Strategy

Long-only, no leverage (the harness forbids both), 7 hourly Solana
assets, $10,000 paper capital, 25% max weight per symbol, ranked by net
PnL over a forward 72h window; a prize requires beating equal-weight
buy-and-hold.

Backtesting on the kit's dev window showed hourly cross-sectional
momentum losing to buy-and-hold after fees in both the recorded
(falling) regime and a return-mirrored (rising) one — these assets
mean-revert at the 1h horizon, and the weakest tercile by trailing
return beat the strongest over the next 12h. So the bot is contrarian:

- **Score** each symbol by blended trailing return
  (0.2·6h + 0.5·12h + 0.3·24h); hold the **4 weakest** at equal weight.
- **Rebalance every 24 bars** with rank-5 hysteresis and a 2%-of-equity
  minimum top-up, to keep turnover (15 bps/side) low.
- **Contrarian regime filter**: scale exposure to 60% when the median
  symbol's blended return exceeds +1%, 35% above +4%; full size into
  weakness.
- **No stop-loss** (it sold the dips this strategy buys); exits happen
  at rebalances when a symbol recovers out of the weakest set.
- No warm-up history? Start equal-weight like the baseline, rotate at
  the first rebalance. A late-window guardrail trim keeps the trade
  count at or above the required 8.

Backtest (next-open fills, 10 bps fee + 5 bps slippage): rolling 72h
windows, recorded + mirrored regimes, beat buy-and-hold in 45% of 128
windows, mean +$4 / median −$4 per $10,000, ~16–18 trades per window,
median max drawdown ~4–6% (guardrail: ≤25%).

## Layout

- `main.py` — the bot (Python 3, standard library only). The grader
  runs `python3 -P -s /bot/main.py`; it speaks bars-replay/v1 on
  stdin/stdout via the vendored SDK.
- `vendor/makefun_bars.py` — byte-identical copy of the kit SDK.
- `tests/test_strategy.py` — unit tests for scoring/targets.

Deterministic: no clock, randomness, network, or environment reads, so
the grader's two executions produce identical action logs.

## License

MIT — see `LICENSE`.
