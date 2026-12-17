"""Write one cold brew concentrate recipe to /output/entry.txt."""

import hashlib
import os

RECIPE = (
    "100g coarse coffee (raw-sugar grains) +500g filtered water (1:5). "
    "Stir 30s; cover jar 16h at 20C. Strain, never squeeze. "
    "Serve 1 part +2 water on ice; 0.1g salt kills bitterness."
)


EXPECTED_SHA256 = "4c26ae75282303ac68be58fd134be0c38987a4dc152c337d094c1a703d30ac86"
EXPECTED_BYTES = 178


def main() -> None:
    data = RECIPE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
