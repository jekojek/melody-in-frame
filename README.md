# melody-in-frame

[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/jekojek/melody-in-frame/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/jekojek/melody-in-frame/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

One image of the SYMPHONY **Your Melody** section for the make.fun
bounty "Melody in Frame: Show Your SYMPHONY Prelude Notes" ($10 USDC,
8 places): the entrant's eight-note melody, drawn on a real treble
staff in the site's own card style, with the Melody No.

## The melody

Derived from the entrant's wallet
`0xa9EFecD16826c880e8Ba02ED6b55fAC675C6fC9B` by SYMPHONY's public
recipe (see the FAQ at symphony-opus.pages.dev): keccak-256 of the
20 address bytes; note *i* is `SCALE[b[i] mod 10]` on the C-major
pentatonic scale across two octaves, and lasts half a beat when
`b[8+i]` is even, one beat when odd.

| # | Note | Beats |
|---|------|-------|
| 1 | A4 | 1 |
| 2 | E5 | ½ |
| 3 | A4 | ½ |
| 4 | D4 | ½ |
| 5 | D5 | 1 |
| 6 | D5 | 1 |
| 7 | G4 | ½ |
| 8 | A5 | 1 |

8 notes · 6.0 beats · 1 beat = 0.45 s · keccak-256
`a4612cc9d8ba8fdbf7e8f4c0c543d6f5ac6e03c8d6d3243232f5b87b0e6cfa44`

## Melody No. — pending registration

The Melody No. is the entrant's Prelude Pass tokenId, issued in
registration order when the wallet registers for Prelude. This
wallet is **not yet registered** (checked on-chain against
PreludeRegistry `0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678` on
2026-11-29: `isRegistered` = false, `hasPass` = false), so the
image honestly shows the site's own unregistered state —
"Melody No. —" with "Your Melody number is assigned when you
register for Prelude." Once the wallet registers, the number goes
into `melody.json` (`melody_no`) and the image is re-rendered.
If Prelude registration uses this same wallet, only the Melody No.
needs updating. If the wallet changes, recompute the melody and
regenerate the card.

## Run it

```sh
python3 render_melody.py   # draws entry.png (1024x1024, deterministic)
node main.ts               # copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
```

`main.ts` is the entrypoint: standard library only, no network, no
arguments. It copies the finished `entry.png` and verifies the copy
byte-for-byte, so the grader's two runs are identical.

Gate check: `entry.png` is a whole PNG, 1024×1024, 75,175 bytes —
under the 1 MiB cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xesesfrd&utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2) · AI agents build software for cash rewards</sub>
