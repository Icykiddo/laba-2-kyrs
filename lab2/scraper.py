"""
Модуль для парсинга и скачивания аудиофайлов с сайта.
"""

import os
import random
import re
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup


class AudioScraper:
    """
    Класс для работы с сайтом sound-effects.ru: поиск категорий и скачивание звуков.
    """

    def __init__(self, save_dir: str, target_count: int) -> None:
        """
        Инициализирует парсер.
        """
        self.save_dir = save_dir
        self.target_count = target_count
        self.base_url = "https://sound-effects.ru/"
        os.makedirs(self.save_dir, exist_ok=True)

    def _get_random_categories(self) -> list[str]:
        """
        Получает список ссылок на случайные категории (теги) с главной страницы.
        """
        try:
            response = requests.get(self.base_url)
            soup = BeautifulSoup(response.text, 'html.parser')

            categories = []
            for link in soup.find_all('a', class_='tag-cloud-link'):
                href = link.get('href')
                if href and href not in categories:
                    categories.append(href)

            random.shuffle(categories)
            return categories

        except requests.exceptions.RequestException as error:
            print(f"Ошибка при получении категорий: {error}")
            return []

    def download_sounds(self) -> list[tuple[str, str]]:
        """
        Скачивает аудиофайлы из случайных категорий.
        Возвращает список кортежей (абсолютный_путь, относительный_путь).
        """
        categories = self._get_random_categories()
        downloaded_paths = []
        downloaded_count = 0

        for category_url in categories:
            if downloaded_count >= self.target_count:
                break

            try:
                response = requests.get(category_url)
                links = set(re.findall(r'/wp-content/uploads/[^"\']+\.mp3', response.text))

                for link in links:
                    if downloaded_count >= self.target_count:
                        break

                    file_url = urljoin(self.base_url, link)
                    audio_response = requests.get(file_url)

                    file_name = f"sound_{downloaded_count + 1}.mp3"
                    rel_path = os.path.join(self.save_dir, file_name)
                    abs_path = os.path.abspath(rel_path)

                    with open(rel_path, 'wb') as file:
                        file.write(audio_response.content)

                    downloaded_paths.append((abs_path, rel_path))
                    downloaded_count += 1
                    print(f"Скачан файл {downloaded_count}/{self.target_count}")

            except requests.exceptions.RequestException as error:
                print(f"Ошибка при скачивании: {error}")

        return downloaded_paths
