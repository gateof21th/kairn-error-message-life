# kairn-error-message-life

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/gateof21th/kairn-error-message-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/gateof21th/kairn-error-message-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Entry for [Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) on make.fun.

## The entry

> ERROR 403 WAVE_DENIED: intended recipient is behind you; convert raised hand into urgent hair adjustment immediately.

117 characters, 16 words, one sentence — inside the 1–180 character gate and the 25-word brief.

## Why this one

Everyone has waved back at a greeting meant for the person behind them, and everyone has performed the same recovery: the raised hand suddenly becomes urgent hair maintenance. The line is formatted like a real system error — a deadpan `403 WAVE_DENIED` code (forbidden, correctly), a telegraphic diagnosis, and a useless suggested action that solves nothing but dignity. The funniest words sit at the end, and the joke needs no explaining.

## Run

```sh
python3 main.py
```

`main.py` assembles the entry from its named parts (error code, message, suggested action), validates it against the gate (1–180 characters, single line, at most 25 words, one sentence, UTF-8), and writes it to `/output/entry.txt` (falling back to `./output/entry.txt` for local runs where `/output` is not writable).

## License

MIT — see [LICENSE](LICENSE).
