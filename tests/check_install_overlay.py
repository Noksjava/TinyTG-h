"""Check that a candidate ZIP overlay replaces app files and preserves saves."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def check_overlay(archive):
    fixtures = {
        "telegram.conf": b"synthetic configuration",
        "love/Telegram/private/production-account_1.key": bytes(range(32)),
        "love/Telegram/tdlib/db.sqlite": b"synthetic database",
        "love/Telegram/tdlib_files/photo": b"synthetic cached bytes",
        "love/Telegram/accounts.json": b"{}",
        "love/Telegram/private/production-account_1-reading.77.json": b'{"42":"5242880"}',
    }
    with ZipFile(archive) as package, TemporaryDirectory() as directory:

        prefix = "telegramsp/conf/"
        assert not any(name.startswith(prefix) for name in package.namelist())
        root = Path(directory)
        package.extractall(root)
        for name, contents in fixtures.items():
            path = root / prefix / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)
        previous_install = {
            "telegramsp/gamedata/main.lua": b"previous application revision",
            "telegramsp/updater.py": b"previous updater revision",
            "telegramsp/update-repository": b"Noksjava/SPGram\n",
        }
        for name, contents in previous_install.items():
            (root / name).write_bytes(contents)
        package.extractall(root)
        for name, contents in previous_install.items():
            current = (root / name).read_bytes()
            assert current == package.read(name) and current != contents, name
        for name, contents in fixtures.items():
            assert (root / prefix / name).read_bytes() == contents, name
    print("Offline ZIP overlay replaced the app and preserved six synthetic persistent files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    check_overlay(parser.parse_args().archive)
