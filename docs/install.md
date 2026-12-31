# Install Avro Phonetic

IBus and Fcitx 5 use the same layout file. Follow the instructions for the input framework you already use.

## 1. Install the m17n add-on

Skip this step if you already have the add-on. On Fedora, run the command for your framework.

**IBus**

```sh
sudo dnf install ibus-m17n
```

**Fcitx 5**

```sh
sudo dnf install fcitx5-m17n
```

## 2. Save the layout

[Download the layout](https://raw.githubusercontent.com/rxvncc/avro-phonetic/main/m17n/bn-avro-phonetic.mim). If your browser displays the file as text, press `Ctrl+S` and save it as `bn-avro-phonetic.mim`.

> Back up any existing file with that name outside `~/.m17n.d/` before replacing it. This layout and [butter-fly04’s layout](https://github.com/butter-fly04/avro-m17n) share the same filename and m17n identifier.

Copy the file to `~/.m17n.d/`, creating the directory if needed. You can do both by running this command from the folder containing the download.

```sh
install -Dm644 bn-avro-phonetic.mim "$HOME/.m17n.d/bn-avro-phonetic.mim"
```

## 3. Add the input source

### GNOME with IBus

Restart IBus to load the layout.

```sh
ibus restart
```

Open **Settings → Keyboard → Input Sources** and add an input source. Search for `avro` under **Bangla** or **Bengali**. Select **bn-avro-phonetic (m17n)** even if a separate `(tb)` entry appears.

If the layout doesn't appear, log out and back in, then try again.

### Fcitx 5

Restart Fcitx 5 in the background.

```sh
fcitx5 -rd
```

If your desktop manages Fcitx 5 and prevents it from restarting, log out and back in.

Open **Fcitx Configuration**, search for `avro` and add **avro-phonetic (M17N)** to your input group. If the layout is hidden, clear **Only Show Current Language**.

## Uninstall

Remove the input source and delete `~/.m17n.d/bn-avro-phonetic.mim`. To restore a previous layout, put your backup in the same directory. Then restart your input framework as described above (`ibus restart` or `fcitx5 -rd`).

[Back to the README](../README.md)
