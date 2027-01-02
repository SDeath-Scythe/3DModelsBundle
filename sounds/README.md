# Hotel sounds

Three sounds for the walk through the hotel. Open `sounds.html` to hear them.

| Sound | File | Length | In the walk |
|---|---|---|---|
| **Courtyard fountain** | `fountain.mp3` | 9 s, repeats | In the courtyard, louder as you come closer, soft from the way to the stairs |
| **Lobby music** | `lobby-music.mp3` | 56 s, repeats | In the lobby, restaurant, lounges, library, spa and lifts |
| **Lift bell** | `lift-bell.mp3` | 2.6 s | When the doors of a lift open |

**Where they come from:** `scripts/make_sounds.py` adds them up from sine waves and noise. No recording, no sample library and no existing tune is used, so nobody else holds rights to them and no licence or credit is needed.

**To make them again:** `python3 sounds/scripts/make_sounds.py`, then `python3 sounds/scripts/make_page.py`, then copy the `.mp3` files to `walkthrough/page/sounds/`.

**To repeat one without a gap:** loop from 0.25 s to 0.25 s plus its length. The files hold a little more at both ends for that.
