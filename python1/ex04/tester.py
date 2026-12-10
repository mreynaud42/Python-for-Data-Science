from rotation import rotate
from load_image import ft_show
from numpy.typing import NDArray
import numpy as np


def main():
    "main of tests"
    array1: NDArray[np.uint8] = rotate("../image/animal.jpeg")
    if array1 is not None:
        ft_show(array1)
    array2: NDArray[np.uint8] = rotate("../image/landscape.jpg")
    if array2 is not None:
        ft_show(array2)


if __name__ == "__main__":
    main()
