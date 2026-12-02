# Aureum

Aureum (also called **goldlab**) is a forecast *evaluation lab* for gold prices (XAU/USD).

It is a place to build honest models, log predictions before the market moves, and measure whether they beat simple baselines. **This is not financial advice.**

## Setup (Phase 0)

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

You should see a green pass for the smoke test. That means the workshop skeleton is working.

## License

MIT license intended for this learning project (confirm before publishing publicly).
