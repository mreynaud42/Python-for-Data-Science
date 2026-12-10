import numpy as np
from numpy.typing import NDArray
from load_image import ft_cut_square


def rotate(path: str) -> NDArray[np.uint8] | None:
    """rotate the image by 90 degrees and return the new array."""
    array: NDArray[np.uint8] = ft_cut_square(path)
    if array is None:
        return None

    array = array.T

    print(f"New shape after Transpose: {array.shape}")
    print(array)

    return array
