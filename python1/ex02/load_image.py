from PIL import Image, UnidentifiedImageError
from PIL.Image import DecompressionBombError
import warnings
import numpy as np
from numpy.typing import NDArray


def ft_load(path: str) -> NDArray[np.uint8] | None:
    """Load an image from path, print its shape, and return its RGB array."""
    try:
        if not isinstance(path, str):
            raise TypeError("path must be a string")

        warnings.simplefilter('error', Image.DecompressionBombWarning)
        img: Image.Image = Image.open(path)
        array: NDArray[np.uint8] = np.array(img)

        print("The shape of image is:", array.shape)

        return array

    except (
        TypeError,
        FileNotFoundError,
        PermissionError,
        UnidentifiedImageError,
        IsADirectoryError,
        DecompressionBombError
    ) as e:
        print(f"{type(e).__name__}: {e}")

    return None
