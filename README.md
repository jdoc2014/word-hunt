# Word Hunt

Play it at https://jdoc2014.github.io/word-hunt/ (on an iPad: Share, then Add to Home Screen).

A word search for early readers, in a world of rainbows, unicorns and fairies.

- 100 puzzles in ten worlds, 500 words, each used once, from "cat" to end-of-first-grade words such as "because". Puzzles come in order; there is no skipping and no hint button, on purpose.
- Words run left to right or top to bottom and never share a letter.
- After finding a word, the child reads it and picks its picture out of three, or four once 50 puzzles are done (world 6). Wrong choices look like the word on purpose (cat, cap, car). A word with no picture is said aloud and picked from written words.
- One pick only. Right earns a star. Wrong earns none: the voice reads the word, the right card lights up and the game moves on. The word is back after two more puzzles (`WAIT`), in the fifth word's spot. With three or more misses the whole puzzle comes back after three more (`REDO`) instead.
- My words lists every word met, 15 to a page: green for right, red for missed. Tapping one asks it again.
- Stars buy things in the star store (`ITEMS`), and each finished world gives a prize.
- Works on iPads from iOS 12. Keep newer JavaScript such as `?.` and newer CSS such as `clamp()` out of `index.html`, and pictures to Unicode 11 or older.
- `words.js` holds the puzzles. `tools/check.cjs` tests the game and `tools/old.cjs` imitates an old iPad.
- `voice.js` is the recorded voice, made by `tools/voice.py` with Kokoro 1.0 (Apache 2.0, voice af_heart, `kokoro-multi-lang-v1_0` from the sherpa-onnx releases) and checked with Whisper. Record new words with `ONLY="word word"` and add the lines to the file. This voice says boy, toy, soil, noise, win, chick and peck poorly, so those are not used.
