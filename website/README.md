# The website

A single page app and the server that answers for it, with `lib/web`.

```console
def-phrase install website
def-phrase run website
```

Then open http://localhost:8000; Ctrl+C stops it. It listens only to your own computer, and answers one request at a time.

| Chapter | Is |
|---|---|
| `answers/` | which request gets which page or data |
| `views/` | a file for each view, with its HTML, style, script and data |
| `page/` | puts the views in one page |

The BMI is worked out by the chapter `body-mass` of the sample `bmi`: `bmi from ../bmi` in `package.txt`.

A request it cannot answer gets a reason:

| Request | Answer |
|---|---|
| another method than `GET` | 405 |
| an address without `/` | 400 |
| longer than 8 KB | 431 |
| no such page or data | 404 |
