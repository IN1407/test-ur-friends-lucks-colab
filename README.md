# test-ur-friends-lucks-colab

A completely unserious Google Colab Python luck tester that gives your friend a wildly random fake IQ and may ask Colab AI to roast the result.

## What it does

- Asks for a friend's name.
- Rolls a random integer from `-100000` to `1000`.
- Gives different messages depending on the result.
- Uses `google.colab.ai.generate_text(...)` for some roast outputs.
- Lets the friend choose whether to test their luck again.

## Important

The generated "IQ" is completely random and is **not** a real intelligence test or measurement.

This script is intended for jokes with friends who are okay with being roasted. Avoid using real personal information in public screenshots or examples.

## Running

Run `main.py` in Google Colab, since it imports:

```python
from google.colab import ai
```

## License

Dedicated to the public domain under **CC0 1.0 Universal**. See `LICENSE` for the legal text.
