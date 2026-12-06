# DataPlot

A minimal Node.js HTTP server (`app.js`) that serves ticker suggestions for a portfolio-plotting application ("PortfolioPlot"). It is an early prototype: the data is static and no plotting or data-fetching is implemented yet.

## Requirements

- Node.js (uses only built-in modules: `fs`, `http`, `url`)

## Running

```
node app.js
```

The server listens on port `3690` and must be started from the repository root, because it reads `./favicon.ico` at startup.

## Endpoints

| Path            | Response                                                                                       |
|-----------------|------------------------------------------------------------------------------------------------|
| `/favicon.ico`  | The site icon (`favicon.ico`). Also referenced as the iOS `apple-touch-icon`.                  |
| `/suggest/`     | HTML page titled "PortfolioPlot" containing a hard-coded list of ticker suggestions (below).   |
| any other path  | Plain text: `Cannot find page.`                                                                |

### `/suggest/` data

Each entry has `id`, `text` and `extra` fields, suitable as a typeahead/autocomplete source:

| Ticker | Name         |
|--------|--------------|
| NFLX   | Netflix Inc. |
| AAPL   | Apple Inc.   |
| INTC   | Intel Corp.  |
| GOOG   | Google Inc.  |

Note: the list is wrapped in HTML tags, so the response is not valid JSON on its own.

## Logging

Every request is logged to the console with an ISO timestamp, the remote address and the full request headers.

## Files

- `app.js` — the server
- `favicon.ico` — site icon
