# BULL RUSH — poidh bounty 1584 entry kit

A mobile-first browser game where you ride a green bull through a crypto market. The bull charges on its own, you tap to jump, tap again in the air for a double jump. Dodge red bears, jump the pits, grab gold poidh coins. The rare golden bull coin starts PUMP MODE: 5 seconds invincible, double points, faster charge. 3 hearts, speed ramps up the longer you survive, best score saved on your device. Built as one self-contained `index.html` with no external assets, fonts, images or audio, open source under the MIT license. All art is drawn with canvas paths, all sound is WebAudio.

Bounty: https://poidh.xyz/base/bounty/1584
Deadline: Sunday Dec 13, 12:59 PM PKT

## Files in this folder

| File | What it is |
|---|---|
| `index.html` | The whole game. Open it in any browser, it just plays. |
| `og-image.png` | Open Graph image, 1200x630. Title plus the bounty credit line. |
| `LICENSE` | MIT license text. |
| `build_og.py` | The script that draws the OG image. Rebuilds `og-image.png`. |
| `README.md` | This file. |

## Claim copy (copy and paste as written)

**Title:**
```
BULL RUSH
```

**Description:**
```
A mobile tap game where you ride a green bull through a crypto market. Kenny rides the bull, the little ape in the purple crown and shades from his poidh avatar. The bull charges on its own, tap to jump, tap again in the air for a double jump. Dodge red bears, jump the pits, grab gold poidh coins, and catch the golden bull coin to start PUMP MODE with double points and 5 seconds invincible. 3 hearts, speed ramps up the longer you survive, best score saved on your device. Bright game colours, a looping melody, jump boings, coin dings and a pump fanfare, all made with WebAudio.

Play it here: [paste live game link here]

The game is open source under the MIT license: [paste GitHub repo link here]
```

## Filing steps (phone first, in order)

1. Save all the files in this folder to your phone.
2. On GitHub, create a new public repo named `bull-rush-game` and upload all the files.
3. Deploy the game free with Netlify Drop: open https://app.netlify.com/drop in your browser, drag the whole folder onto the page, copy the live link it gives you. If the site comes up private, set the project's own visibility to Public in Netlify before filing.
4. Open the live game on your phone and play one full round to check it works.
5. Take a screenshot of the game as your claim image.
6. Open https://poidh.xyz/base/bounty/1584, tap Submit claim, upload the screenshot as the claim image, paste the title above, paste the description above with your live game link and your GitHub repo link in place of the brackets, then submit and sign.
7. Deadline: Sunday Dec 13, 12:59 PM PKT.

## Build note (what was verified)

- The JavaScript was extracted from `index.html` and passed `node --check` with no errors.
- Game logic unit tests in Node, 32 passed, 0 failed, using the exact code from the file: single jump reaches 134.4 pixels and clears a 56 pixel bear; double jump reaches 248.0 pixels, higher than a single jump; collision detects an overlapping bear and correctly misses when the bull is above the bear; a normal coin adds 10 points; a coin in pump mode adds 20; falling in a pit costs one life and costs nothing while invincible; a bear hit while invincible costs no life; three hits end the game; speed rises with distance from 5 to a cap of 11; a short tap cuts the jump for variable jump height; pump mode makes the bull invincible to bears.
- Two test checks failed on the first run and were traced to test code, not game code: the continuous jump formula differs from the discrete frame simulation by a few pixels, and the first double jump test measured the apex in the same loop that fired the second jump. Clean reruns passed all checks.
- No external resources in `index.html`: zero script src, link, img, @import, url() or fetch calls. The only http URL in the file is the footer link to the bounty page, which the brief requires. No external fonts, images or audio files anywhere.
- Visible copy scanned: zero dashes and zero hyphens in the game UI, and no bounty number in the game UI. Claim title and description scanned: no dashes and no bounty number.
- The OG image was read back at full size: title, tagline, bull, bear, coins, candlestick skyline and bounty line are legible and nothing is cut off. One coin sits partly behind the tagline text, cosmetic only.
- Game logic traced through once: start, jump, double jump, coin, pump mode, bear hit, pit fall, game over at 0 hearts, best score persists in localStorage, pause works, sound toggle works.
- Kenny rider added after the logic tests: a small ape rider with purple crown and shades, drawn from Kenny's poidh avatar, rides the bull. The rider is drawn with canvas paths in drawRider, called on every frame next to drawBull, and named on the start screen. The change was drawing and text only, no game logic touched; JavaScript passed node --check after the edit, and the OG image was rebuilt and read back with the rider visible.
- Honest limit: the game could not be live playtested in this environment, so play one full round on the live link at step 4 before filing.
