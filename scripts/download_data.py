"""Download a zip archive from the web and extract it.

Writes the zip file and the files it contains to a folder of raw data.
"""

import os

import click
import kagglehub
import shutil


@click.command()
@click.option(
    "--url", type=str, required=True, help="URL of the Kaggle dataset."
)
@click.option(
    "--write-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the raw data in (created if it doesn't exist).",
)
def main(url, write_to):
    """Download the zip archive at URL and extract its files."""

    os.makedirs(write_to, exist_ok=True)

    kaggle_path = url.replace('https://www.kaggle.com/datasets/', '')
    kagglehub.dataset_download(kaggle_path, output_dir=write_to, force_download=True)
    shutil.rmtree(f'{write_to}/.complete')


if __name__ == "__main__":
    main()
