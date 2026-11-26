from pathlib import Path
from PIL import Image, ImageFilter, ImageOps, UnidentifiedImageError

def process_and_save_image(image: Image.Image, output_path: Path) -> None:
    kernel = ImageFilter.Kernel(
        (3, 3),
        [
            1, 2, 1,
            2, 4, 2,
            1, 2, 1
        ],
        scale=16,
    )

    filtered_image = image.filter(kernel)
    result_image = ImageOps.autocontrast(filtered_image)

    try:
        result_image.save(output_path, format="JPEG")
    except OSError as error:
        print(f"Ошибка при сохранении изображения: {error}")
        return

    print("Результат сохранён:", output_path)

def building_path_open_file() -> None:
    filename = input("Введите имя изображения (image1.jpg или image2.png): ")

    if not filename:
        print("Ошибка: Введите имя файла")
        return

    project_dir = Path(__file__).resolve().parent
    image_path = project_dir / "data" / "input" / filename
    output_path = project_dir / "data" / "output" / "result.jpg"

    try:
        with image_path.open("rb") as image_file:
            with Image.open(image_file) as image:
                rgb_image = image.convert("RGB")
        print("Файл успешно открыт:", image_file.name)
    except FileNotFoundError:
        print("Ошибка: Файл не найден")
        return
    except PermissionError:
        print(
            f"Ошибка: Нет прав на чтение файла {filename}. "
            "Обратитесь к администратору"
        )
        return
    except UnidentifiedImageError:
        print("Ошибка: Не удалось распознать изображение")
        return
    except OSError as error:
        print(f"Ошибка при чтении изображения: {error}")
        return

    process_and_save_image(rgb_image, output_path)

def main() -> None:
    building_path_open_file()

if __name__ == '__main__':
    main()
