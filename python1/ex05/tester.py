from load_image import ft_load, ft_show
from pimp_image import ft_invert, ft_red, ft_green, ft_blue, ft_grey
from numpy.typing import NDArray


def main():
    """Load landscape.jpg and apply all color filters."""
    img_array: NDArray = ft_load("../image/landscape.jpg")
    if img_array is None:
        return

    img_invert_array: NDArray = ft_invert(img_array.copy())
    img_red_array: NDArray = ft_red(img_array.copy())
    img_green_array: NDArray = ft_green(img_array.copy())
    img_blue_array: NDArray = ft_blue(img_array.copy())
    img_grey_array: NDArray = ft_grey(img_array.copy())

    try:
        ft_show(img_array)
        ft_show(img_invert_array)
        ft_show(img_red_array)
        ft_show(img_green_array)
        ft_show(img_blue_array)
        ft_show(img_grey_array)
    except KeyboardInterrupt as e:
        print(f"{type(e).__name__}")


if __name__ == "__main__":
    main()
