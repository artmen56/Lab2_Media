from pathlib import Path

def building_path_open_file() -> None:
    filename = input("Введите имя изображения (image1.jpg или image2.png): ")

    project_dir = Path(__file__).resolve().parent
    image_path = project_dir / "data" / "input" / filename

    try:
        with image_path.open("rb") as image_file:
            print("Файл успешно открыт:", image_file.name)
    except FileNotFoundError:
        print("Файл не найден:", image_path)

def main() -> None:
    building_path_open_file()

if __name__ == '__main__':
    main()
