def getting_file_name() -> None:
    filename = input("Введите имя изображения (image1.jpg или image2.png): ")
    print("Вы выбрали:", filename)

def main() -> None:
    getting_file_name()

if __name__ == '__main__':
    main()
