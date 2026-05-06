# kittyplot

Matplotlib configured for terminals that support the [Kitty graphics protocol](https://sw.kovidgoyal.net/kitty/graphics-protocol/) — such as [Kitty](https://sw.kovidgoyal.net/kitty/) and [Ghostty](https://ghostty.org).

## Usage

```python
import kittyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 1, 3])
plt.show()
```

Drop-in replacement for `import matplotlib.pyplot as plt`.

## Configuration

All settings go through `configure()`:

```python
plt.configure(
    theme="dracula",      # any matplotlib style (default: None)
    transparent=True,     # transparent legend background (default: True)
    fit_terminal=True,    # size figures to fit the terminal (default: False)
)
```

## Installation

```sh
git clone https://github.com/ArianGohari/kittyplot ~/.local/share/kittyplot
pip install -e ~/.local/share/kittyplot
```
