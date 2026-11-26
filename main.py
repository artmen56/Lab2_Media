from pathlib import Path
from PIL import Image, ImageFilter, ImageOps, UnidentifiedImageError
from datetime import datetime

def write_log(log_path: Path, filename: str, status: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] Файл: {filename} | "
        f"Фильтр: Свёртка 3×3 и автоконтраст | Статус: {status}\n"
    )

    try:
        with log_path.open("a", encoding="UTF-8") as log_file:
            log_file.write(entry)
    except OSError as error:
        print(f"Ошибка при записи в журнал: {error}")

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

    result_image.save(output_path, format="JPEG")

def building_path_open_file() -> None:
    filename = input("Введите имя изображения (image1.jpg или image2.png): ")

    if not filename:
        print("Ошибка: Введите имя файла")
        return

    if "/" in filename or filename in {".", ".."}:
        print("Ошибка: Введите только имя файла, например image2.png")
        return

    project_dir = Path(__file__).resolve().parent
    image_path = project_dir / "data" / "input" / filename
    output_path = project_dir / "data" / "output" / "result.jpg"
    log_path = project_dir / "logs" / "history.txt"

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
        write_log(log_path, filename, "Ошибка доступа")
        return
    
    except UnidentifiedImageError:
        print("Ошибка: Не удалось распознать изображение")
        return
    
    except OSError as error:
        print(f"Ошибка при чтении изображения: {error}")
        return

    try:
        process_and_save_image(rgb_image, output_path)

    except PermissionError as error:
        print(f"Ошибка при сохранении изображения: {error}")
        write_log(log_path, filename, "Ошибка доступа")
        return

    except OSError as error:
        print(f"Ошибка при сохранении изображения: {error}")
        return

    print("Результат сохранён:", output_path)
    write_log(log_path, filename, "Успешно")

def main() -> None:
    building_path_open_file()

if __name__ == '__main__':
    main()
