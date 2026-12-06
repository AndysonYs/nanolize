# The film of the page

`nanolize-film-1080.mp4` (1920x1080), `nanolize-film-720.mp4` (1280x720) and `nanolize-film-480.mp4` (854x480): the
project's film, 100 seconds, with its subtitles in the picture. All three were encoded from the film as it was given
(1920x1080, H.264, 22 Mb/s) so that a browser can stream them from a plain web server:

- H.264 with a key frame every 2 s (48 frames, closed) and a ceiling on the bit rate (4,000, 1,800 and 650 kb/s), so
  that a move in the film is quick and the stream is even; CRF 23, 23 and 26, preset slow. On average they are 2,560,
  840 and 320 kb/s with their sound (the page's script is told these figures: `data-kbps`).
- The sound is AAC, 128, 112 and 64 kb/s.
- The index (moov) is in front (`-movflags +faststart`), so play begins on the first bytes.

The page's script ("the film" in src/base.html) fetches only the index when the section comes near the window,
takes the size that fits the window and the connection, and takes a lighter one when the film arrives too slowly.
While another size is fetched, the script holds the picture as it stood, so that a change of size is not a moment of
black.
The three files are served from this folder as they are; the build does not touch them.
