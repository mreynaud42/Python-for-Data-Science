from numpy.typing import NDArray


def ft_invert(array: NDArray) -> NDArray:
    """Inverts the color of the image received."""
    return 255 - array


def ft_red(array: NDArray) -> NDArray:
    """Keeps only the red channel of the image received."""
    return [1, 0, 0] * array


def ft_green(array: NDArray) -> NDArray:
    """Keeps only the green channel of the image received."""
    array[:, :, 0] -= array[:, :, 0]
    array[:, :, 2] -= array[:, :, 2]
    return array


def ft_blue(array: NDArray) -> NDArray:
    """Keeps only the blue channel of the image received."""
    array[:, :, 0:2] = 0
    return array


def ft_grey(array: NDArray) -> NDArray:
    """Converts an RGB image to grayscale using the green channel."""
    array[:, :, 0] = array[:, :, 2] = array[:, :, 1]
    return array
