import csv
import os
import zipfile
from io import TextIOWrapper
from zipfile import ZipFile

import pandas as pd
from pypdf import PdfReader

CURRENT_FILE = os.path.abspath(__file__)  # получаем абсолютный путь к текущему файлу
CURRENT_DIRECTORY = os.path.dirname(CURRENT_FILE)  # получаем абсолютный путь к текущей директории, где находится файл
TMP_DIR = os.path.join(CURRENT_DIRECTORY, 'tmp')  # делаем склейку пути к текущей директории и папки tmp
ARCHIVE_DIR = os.path.join(CURRENT_DIRECTORY, "resources")

zip_path = os.path.join(ARCHIVE_DIR, "files.zip")


def create_archive():
    if not os.path.exists(ARCHIVE_DIR):  # проверяем существует ли папка
        os.mkdir(ARCHIVE_DIR)  # создаем папку если её нет
    with zipfile.ZipFile(zip_path, 'w') as zip_file:  # создаем архив
        for file in ("test_1.pdf", "test_2.xlsx", "test_3.csv"):  # добавляем файлы в архив
            add_file = os.path.join(TMP_DIR, file)  # склеиваем путь к файлам которые добавляют в архив
            zip_file.write(add_file, os.path.basename(add_file))  # добавляем файл в архив

    # открываем архив и печатаем названия файлов в архиве
    with ZipFile(zip_path) as zip_file:
        print(zip_file.namelist())


def read_files():
    # 1. Читаем файл pdf
    with zipfile.ZipFile(zip_path) as zip_file:
        with zip_file.open('test_1.pdf') as pdf_file:
            # Получаем текст из всех страниц:
            for page in PdfReader(pdf_file).pages:
                text = page.extract_text()
                print(text)

                assert text == 'Пример pdf '

    # 2. Читаем файл xlsx
    with zipfile.ZipFile(zip_path) as zip_file:
        with zip_file.open('test_2.xlsx') as xlsx_file:
            # Отображаем данные из файла в табличном виде
            print(pd.read_excel(xlsx_file).head)

    # 3. Читаем файл csv
    with zipfile.ZipFile(zip_path) as zip_file:
        with zip_file.open('test_3.csv') as csv_file:
            # читаем содержимое файла, декодируем его и преобразуем в список
            content = csv_file.read().decode('utf-8-sig')
            csvreader = list(csv.reader(content.splitlines()))
            print(csvreader[0])

    # with zipfile.ZipFile(zip_path) as zip_file:
    #     with zip_file.open('test_3.csv') as csv_file:
    #         csvreader = list(csv.reader(TextIOWrapper(csv_file,'utf-8-sig')))
    #         print(csvreader[0])


def test_pack_files():
    create_archive()
    read_files()
