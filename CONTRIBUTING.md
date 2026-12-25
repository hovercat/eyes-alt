# Want to help?

**Found a bug or have an idea?** [Open an issue](https://github.com/hovercat/eyes-alt/issues/new/choose). For a security hole, see [SECURITY.md](SECURITY.md) instead.

**Want to change something yourself?** For anything bigger, open an issue first, so you don't work for nothing. Then send a pull request:

- One change per pull request. Say why you want it, the code shows the rest.
- GitHub runs all tests. They have to be green before it can be merged.
- Your change gets the same [license](LICENSE) as the rest.

## Run the tests

You need [uv](https://docs.astral.sh/uv/). In this folder, run:

```sh
./test_eyes.py
```

It compares the simulated eyes with those of 84 real people, and fails if they drift apart.
