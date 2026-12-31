# youtube_storage_fixed.py (v2 - multilingual menu, explicit file selection)
import cv2
import numpy as np
import os
import math
import subprocess
import tempfile
import shutil
import sys
import re
import hashlib
import hmac
import secrets
import struct
from collections import Counter

TEXTS = {
    "uk": {
        "choose_lang": "Оберіть мову / Choose language / Выберите язык:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Введіть 1/2/3 [1]: ",
        "title": "🎥 YouTube File Storage (6 FPS)",
        "menu_prompt": "Що ви хочете зробити?",
        "menu_0": "  0 — Ознайомитися з інструкцією",
        "menu_1": "  1 — Закодувати файл у відео",
        "menu_2": "  2 — Декодувати відео у файл",
        "menu_3": "  3 — Вихід",
        "enter_choice": "\nВведіть 0-3: ",
        "instr_title": "ІНСТРУКЦІЯ",
        "instr_body": (
            "Як це працює:\n"
            "  • Програма перетворює будь-який файл на відео (MP4) і назад.\n"
            "  • Дані кодуються кольоровими блоками (16 кольорів = 4 біти на блок).\n"
            "  • Можна ввімкнути шифрування (AES-подібне, автентифіковане) ключем.\n\n"
            "Вибір файлів (ВАЖЛИВО):\n"
            "  • Програма НЕ працює «сама по собі» з випадковою папкою.\n"
            "  • Для кодування ви маєте ЯВНО обрати вхідний файл (вставити шлях або відкрити вікно вибору).\n"
            "  • Для декодування — явно обрати відео та папку для збереження.\n"
            "  • Якщо в поточній папці знайдено файл за замовчуванням (input.* / output.mp4 / key.txt) —\n"
            "    програма лише запропонує його, але рішення за вами.\n\n"
            "Автопошук за замовчуванням (підказка):\n"
            "  • Ключ: key.txt у папці запуску (якщо є — пропонується автоматично).\n"
            "  • Вхідний файл для кодування: перший придатний файл у папці запуску (пропонується).\n"
            "  • Вихідне відео: output.mp4 (пропонується).\n\n"
            "Поради:\n"
            "  • Для надійності тримайте ffmpeg встановленим у системі.\n"
            "  • Не змінюйте параметри формату, інакше сумісність з іншою версією зламається.\n"
            "  • На Windows можна перетягнути файл у вікно термінала, щоб вставити шлях."
        ),
        "press_enter": "\nНатисніть Enter, щоб повернутися до меню...",
        "goodbye": "👋 Вихід",
        "unknown_choice": "❌ Невідомий вибір: {choice}",
        "file_not_found": "❌ Файл не знайдено або це папка: {path}",
        "video_not_found": "❌ Відеофайл не знайдено: {path}",
        "dir_not_found": "❌ Папку не знайдено: {path}",
        "pick_input": "Введіть шлях до файлу для кодування (або Enter = вибрати через вікно",
        "pick_input_default": ", Enter без нічого = взяти за замовчуванням [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Введіть назву/шлях вихідного відео [{default}]: ",
        "pick_video": "Введіть шлях до відео для декодування (або Enter = вибрати через вікно",
        "pick_dir": "Введіть папку для збереження результату [{default}]: ",
        "use_default": "Використати за замовчуванням: {path}",
        "no_default": "Автоматично придатний файл не знайдено — вкажіть шлях вручну.",
        "picker_fail": "⚠️ Вікно вибору файлів недоступне ({err}). Вставте шлях вручну.",
        "picker_title_in": "Оберіть вхідний файл",
        "picker_title_video": "Оберіть відео для декодування",
        "picker_title_dir": "Оберіть папку для збереження",
        "picker_title_out": "Оберіть місце збереження відео",
        "key_loaded": "🔑 Ключ завантажено з {path}",
        "key_empty": "⚠️ Файл {path} порожній",
        "key_not_found": "ℹ️ Файл key.txt не знайдено, шифрування не використовується",
        "key_error": "⚠️ Помилка читання ключа: {err}",
        "key_prompt": "Ввести шлях до key.txt вручну? (Enter = пропустити / використовувати стандартний): ",
        "enc_title": "📤 КОДУВАННЯ ФАЙЛУ",
        "dec_title": "📥 ДЕКОДУВАННЯ ВІДЕО",
        "file_label": "📄 Файл: {name}",
        "size_label": "📦 Розмір: {n} байт",
        "encrypted": "🔐 Дані зашифровано",
        "decrypted": "🔓 Дані розшифровано",
        "no_decrypt": "⚠️ Дані без розшифрування",
        "header_label": "📋 Заголовок: {header}",
        "total_blocks": "🎨 Усього блоків: {n}",
        "eof_blocks": "🏁 Маркер кінця: {n} блоків",
        "frames_needed": "🎬 Потрібно кадрів: {n}",
        "duration": "⏱️  Тривалість відео: {sec:.1f} сек",
        "temp_dir": "📁 Тимчасова папка: {path}",
        "frame_progress": "\n🖼️  Кадр {cur}/{total}",
        "shield_frames": "\n🛡️  Створення захисних кадрів...",
        "shield_frame": "  🟦 Захисний кадр {i}/5",
        "converting": "\n🎞️  Конвертація в MP4...",
        "ffmpeg_ok": "✅ Конвертація через FFmpeg успішна",
        "ffmpeg_fail": "⚠️ FFmpeg недоступний, використовую OpenCV...",
        "tmp_deleted": "🧹 Тимчасові файли видалено",
        "video_saved": "\n✅ Відео збережено: {path}",
        "video_info": "📊 Розмір: {size} байт ({mb:.2f} MB)",
        "frames_info": "🎬 Кадрів: {n}",
        "dur_info": "⏱️  Тривалість: {sec:.1f} сек",
        "open_fail": "❌ Не вдалося відкрити відео",
        "stat_frames": "📹 Усього кадрів: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Роздільна здатність: {w}x{h}",
        "progress": "  Прогрес: {cur}/{total} | Швидкість: {speed:.1f} кадр/сек | Кеш: {cache:.1f}%",
        "stats": "\n📊 Статистика: {blocks} блоків за {sec:.1f} сек",
        "cache_stats": "  🎯 Кеш: влучань {hits}, промахів {misses}",
        "frames_processed": "  🔄 Кадрів оброблено: {n}",
        "bytes_got": "📦 Отримано байт: {n}",
        "eof_found": "✅ Знайдено маркер кінця на позиції {pos}",
        "bytes_after": "📦 Байт після обрізання: {n}",
        "eof_not_found": "⚠️ Маркер кінця не знайдено",
        "header_found": "\n✅ Знайдено заголовок: {name}, розмір: {size} байт",
        "restored": "\n✅ Файл відновлено: {path}",
        "restored_size": "📏 Розмір: {n} байт",
        "size_match": "✅ Розмір збігається з оригіналом",
        "size_mismatch": "⚠️ Розмір не збігається: {got} != {expected}",
        "header_not_found": "❌ Заголовок не знайдено",
        "saved_raw": "\n💾 Дані збережено: {path}",
        "enc_banner": "🎬 КОДУВАЛЬНИК YouTube (6 FPS)",
        "dec_banner": "🎬 ДЕКОДЕР YouTube",
        "grid_info": "📊 Сітка: {bx} x {by} блоків",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Шифрування: {state}",
        "on": "УВІМК",
        "off": "ВИМК",
        "key_info": "🔐 Ключ: {state}",
        "key_yes": "Є",
        "key_no": "НЕМАЄ",
        "key_required": "Ви не ввели ключ шифрування.",
    },
    "en": {
        "choose_lang": "Choose language / Оберіть мову / Выберите язык:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Enter 1/2/3 [1]: ",
        "title": "🎥 YouTube File Storage (6 FPS)",
        "menu_prompt": "What do you want to do?",
        "menu_0": "  0 — Show instructions",
        "menu_1": "  1 — Encode a file into a video",
        "menu_2": "  2 — Decode a video into a file",
        "menu_3": "  3 — Exit",
        "enter_choice": "\nEnter 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nPress Enter to return to the menu...",
        "goodbye": "👋 Bye",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Key loaded from {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt not found, encryption disabled",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "📤 ENCODING FILE",
        "dec_title": "📥 DECODING VIDEO",
        "file_label": "📄 File: {name}",
        "size_label": "📦 Size: {n} bytes",
        "encrypted": "🔐 Data encrypted",
        "decrypted": "🔓 Data decrypted",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Video saved: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Could not open video",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ File restored: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ Header not found",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "You did not enter the encryption key.",
    },
    "ru": {
        "choose_lang": "Выберите язык / Choose language / Оберіть мову:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Введите 1/2/3 [1]: ",
        "title": "🎥 YouTube File Storage (6 FPS)",
        "menu_prompt": "Что вы хотите сделать?",
        "menu_0": "  0 — Ознакомиться с инструкцией",
        "menu_1": "  1 — Закодировать файл в видео",
        "menu_2": "  2 — Декодировать видео в файл",
        "menu_3": "  3 — Выход",
        "enter_choice": "\nВведите 0-3: ",
        "instr_title": "ИНСТРУКЦИЯ",
        "instr_body": (
            "Как это работает:\n"
            "  • Программа превращает любой файл в видео (MP4) и обратно.\n"
            "  • Данные кодируются цветными блоками (16 цветов = 4 бита на блок).\n"
            "  • Можно включить шифрование (аутентифицированное) ключом.\n\n"
            "Выбор файлов (ВАЖНО):\n"
            "  • Программа НЕ работает «сама по себе» со случайной папкой.\n"
            "  • Для кодирования вы должны ЯВНО выбрать входной файл (вставить путь или открыть окно выбора).\n"
            "  • Для декодирования — явно выбрать видео и папку для сохранения.\n"
            "  • Если в текущей папке найден файл по умолчанию (input.* / output.mp4 / key.txt),\n"
            "    программа только предложит его — решение за вами.\n\n"
            "Автопоиск по умолчанию (только подсказка):\n"
            "  • Ключ: key.txt в папке запуска (если есть — предлагается автоматически).\n"
            "  • Входной файл для кодирования: первый подходящий файл в папке запуска (предлагается).\n"
            "  • Выходное видео: output.mp4 (предлагается).\n\n"
            "Советы:\n"
            "  • Для надёжности держите ffmpeg установленным в системе.\n"
            "  • Не меняйте параметры формата, иначе совместимость сломается.\n"
            "  • На Windows можно перетащить файл в окно терминала, чтобы вставить путь."
        ),
        "press_enter": "\nНажмите Enter, чтобы вернуться в меню...",
        "goodbye": "👋 Выход",
        "unknown_choice": "❌ Неизвестный выбор: {choice}",
        "file_not_found": "❌ Файл не найден или это папка: {path}",
        "video_not_found": "❌ Видеофайл не найден: {path}",
        "dir_not_found": "❌ Папка не найдена: {path}",
        "pick_input": "Введите путь к файлу для кодирования (или Enter = открыть окно выбора",
        "pick_input_default": ", Enter без ввода = взять по умолчанию [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Введите имя/путь выходного видео [{default}]: ",
        "pick_video": "Введите путь к видео для декодирования (или Enter = открыть окно выбора",
        "pick_dir": "Введите папку для сохранения результата [{default}]: ",
        "use_default": "Использовать по умолчанию: {path}",
        "no_default": "Подходящий файл по умолчанию не найден — укажите путь вручную.",
        "picker_fail": "⚠️ Окно выбора файлов недоступно ({err}). Вставьте путь вручную.",
        "picker_title_in": "Выберите входной файл",
        "picker_title_video": "Выберите видео для декодирования",
        "picker_title_dir": "Выберите папку для сохранения",
        "picker_title_out": "Выберите место сохранения видео",
        "key_loaded": "🔑 Ключ загружен из {path}",
        "key_empty": "⚠️ Файл {path} пустой",
        "key_not_found": "ℹ️ Файл key.txt не найден, шифрование не используется",
        "key_error": "⚠️ Ошибка чтения ключа: {err}",
        "key_prompt": "Ввести путь к key.txt вручную? (Enter = пропустить / использовать стандартный): ",
        "enc_title": "📤 КОДИРОВАНИЕ ФАЙЛА",
        "dec_title": "📥 ДЕКОДИРОВАНИЕ ВИДЕО",
        "file_label": "📄 Файл: {name}",
        "size_label": "📦 Размер: {n} байт",
        "encrypted": "🔐 Данные зашифрованы",
        "decrypted": "🔓 Данные расшифрованы",
        "no_decrypt": "⚠️ Данные без расшифровки",
        "header_label": "📋 Заголовок: {header}",
        "total_blocks": "🎨 Всего блоков: {n}",
        "eof_blocks": "🏁 Маркер конца: {n} блоков",
        "frames_needed": "🎬 Нужно кадров: {n}",
        "duration": "⏱️  Длительность видео: {sec:.1f} сек",
        "temp_dir": "📁 Временная папка: {path}",
        "frame_progress": "\n🖼️  Кадр {cur}/{total}",
        "shield_frames": "\n🛡️  Создание защитных кадров...",
        "shield_frame": "  🟦 Защитный кадр {i}/5",
        "converting": "\n🎞️  Конвертация в MP4...",
        "ffmpeg_ok": "✅ Конвертация через FFmpeg успешна",
        "ffmpeg_fail": "⚠️ FFmpeg недоступен, использую OpenCV...",
        "tmp_deleted": "🧹 Временные файлы удалены",
        "video_saved": "\n✅ Видео сохранено: {path}",
        "video_info": "📊 Размер: {size} байт ({mb:.2f} MB)",
        "frames_info": "🎬 Кадров: {n}",
        "dur_info": "⏱️  Длительность: {sec:.1f} сек",
        "open_fail": "❌ Не удалось открыть видео",
        "stat_frames": "📹 Всего кадров: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Разрешение: {w}x{h}",
        "progress": "  Прогресс: {cur}/{total} | Скорость: {speed:.1f} кадр/сек | Кеш: {cache:.1f}%",
        "stats": "\n📊 Статистика: {blocks} блоков за {sec:.1f} сек",
        "cache_stats": "  🎯 Кеш: попаданий {hits}, промахов {misses}",
        "frames_processed": "  🔄 Кадров обработано: {n}",
        "bytes_got": "📦 Получено байт: {n}",
        "eof_found": "✅ Найден маркер конца на позиции {pos}",
        "bytes_after": "📦 Байт после обрезки: {n}",
        "eof_not_found": "⚠️ Маркер конца не найден",
        "header_found": "\n✅ Найден заголовок: {name}, размер: {size} байт",
        "restored": "\n✅ Файл восстановлен: {path}",
        "restored_size": "📏 Размер: {n} байт",
        "size_match": "✅ Размер совпадает с оригиналом",
        "size_mismatch": "⚠️ Размер не совпадает: {got} != {expected}",
        "header_not_found": "❌ Заголовок не найден",
        "saved_raw": "\n💾 Данные сохранены: {path}",
        "enc_banner": "🎬 КОДИРОВЩИК YouTube (6 FPS)",
        "dec_banner": "🎬 ДЕКОДЕР YouTube",
        "grid_info": "📊 Сетка: {bx} x {by} блоков",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Шифрование: {state}",
        "on": "ВКЛ",
        "off": "ВЫКЛ",
        "key_info": "🔐 Ключ: {state}",
        "key_yes": "ЕСТЬ",
        "key_no": "НЕТ",
        "key_required": "Вы не ввели ключ шифрования.",
    },
    "es": {
        "choose_lang": "Elige idioma / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Introduce número [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "¿Qué quieres hacer?",
        "menu_0": "  0 — Mostrar instrucciones",
        "menu_1": "  1 — Codificar archivo a video",
        "menu_2": "  2 — Decodificar video a archivo",
        "menu_3": "  3 — Salir",
        "enter_choice": "\nElige 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nPulsa Enter para volver al menú...",
        "goodbye": "👋 Adiós",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Clave cargada desde {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt no encontrado, cifrado desactivado",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 CODIFICAR ARCHIVO",
        "dec_title": "🔓 DECODIFICAR VIDEO",
        "file_label": "📄 Archivo: {name}",
        "size_label": "📊 Tamaño: {n} bytes",
        "encrypted": "🔒 Datos cifrados",
        "decrypted": "🔓 Datos descifrados",
        "no_decrypt": "⚠️ Datos no descifrados",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Video guardado: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ No se pudo abrir el video",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ Marcador EOF no encontrado",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Archivo restaurado: {path}",
        "restored_size": "📊 Tamaño: {n} bytes",
        "size_match": "✅ El tamaño coincide",
        "size_mismatch": "⚠️ El tamaño no coincide: {got} != {expected}",
        "header_not_found": "❌ Encabezado no encontrado",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "No ingresaste la clave de cifrado.",
    },
    "fr": {
        "choose_lang": "Choisissez la langue / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Entrez le numéro [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "Que voulez-vous faire ?",
        "menu_0": "  0 — Afficher les instructions",
        "menu_1": "  1 — Encoder un fichier en vidéo",
        "menu_2": "  2 — Décoder une vidéo en fichier",
        "menu_3": "  3 — Quitter",
        "enter_choice": "\nChoisissez 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nAppuyez sur Entrée pour revenir au menu...",
        "goodbye": "👋 Au revoir",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Clé chargée depuis {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt introuvable, chiffrement désactivé",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 ENCODAGE DU FICHIER",
        "dec_title": "🔓 DÉCODAGE DE LA VIDÉO",
        "file_label": "📄 Fichier : {name}",
        "size_label": "📊 Taille : {n} octets",
        "encrypted": "🔒 Données chiffrées",
        "decrypted": "🔓 Données déchiffrées",
        "no_decrypt": "⚠️ Données non déchiffrées",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Vidéo enregistrée : {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Impossible d'ouvrir la vidéo",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ Marqueur EOF introuvable",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Fichier restauré : {path}",
        "restored_size": "📊 Taille : {n} octets",
        "size_match": "✅ La taille correspond",
        "size_mismatch": "⚠️ La taille ne correspond pas : {got} != {expected}",
        "header_not_found": "❌ En-tête introuvable",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Vous n'avez pas saisi la clé de chiffrement.",
    },
    "de": {
        "choose_lang": "Sprache wählen / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Nummer eingeben [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "Was möchtest du tun?",
        "menu_0": "  0 — Anleitung anzeigen",
        "menu_1": "  1 — Datei in Video kodieren",
        "menu_2": "  2 — Video in Datei dekodieren",
        "menu_3": "  3 — Beenden",
        "enter_choice": "\nWähle 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nEnter drücken, um zum Menü zurückzukehren...",
        "goodbye": "👋 Tschüss",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Schlüssel geladen von {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt nicht gefunden, Verschlüsselung aus",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 DATEI KODIEREN",
        "dec_title": "🔓 VIDEO DEKODIEREN",
        "file_label": "📄 Datei: {name}",
        "size_label": "📊 Größe: {n} Bytes",
        "encrypted": "🔒 Daten verschlüsselt",
        "decrypted": "🔓 Daten entschlüsselt",
        "no_decrypt": "⚠️ Daten nicht entschlüsselt",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Video gespeichert: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Video konnte nicht geöffnet werden",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF-Markierung nicht gefunden",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Datei wiederhergestellt: {path}",
        "restored_size": "📊 Größe: {n} Bytes",
        "size_match": "✅ Größe stimmt überein",
        "size_mismatch": "⚠️ Größe stimmt nicht: {got} != {expected}",
        "header_not_found": "❌ Header nicht gefunden",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Sie haben den Verschlüsselungsschlüssel nicht eingegeben.",
    },
    "pt": {
        "choose_lang": "Escolha o idioma / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Digite o número [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "O que você quer fazer?",
        "menu_0": "  0 — Mostrar instruções",
        "menu_1": "  1 — Codificar arquivo em vídeo",
        "menu_2": "  2 — Decodificar vídeo em arquivo",
        "menu_3": "  3 — Sair",
        "enter_choice": "\nEscolha 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nPressione Enter para voltar ao menu...",
        "goodbye": "👋 Tchau",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Chave carregada de {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt não encontrado, criptografia desativada",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 CODIFICAR ARQUIVO",
        "dec_title": "🔓 DECODIFICAR VÍDEO",
        "file_label": "📄 Arquivo: {name}",
        "size_label": "📊 Tamanho: {n} bytes",
        "encrypted": "🔒 Dados criptografados",
        "decrypted": "🔓 Dados descriptografados",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Vídeo salvo: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Não foi possível abrir o vídeo",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Arquivo restaurado: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ Cabeçalho não encontrado",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Você não inseriu a chave de criptografia.",
    },
    "pl": {
        "choose_lang": "Wybierz język / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Wpisz numer [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "Co chcesz zrobić?",
        "menu_0": "  0 — Pokaż instrukcje",
        "menu_1": "  1 — Zakoduj plik do wideo",
        "menu_2": "  2 — Zdekoduj wideo do pliku",
        "menu_3": "  3 — Wyjście",
        "enter_choice": "\nWybierz 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nNaciśnij Enter, aby wrócić do menu...",
        "goodbye": "👋 Cześć",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Klucz wczytany z {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ Nie znaleziono key.txt, szyfrowanie wyłączone",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 KODOWANIE PLIKU",
        "dec_title": "🔓 DEKODOWANIE WIDEO",
        "file_label": "📄 Plik: {name}",
        "size_label": "📊 Rozmiar: {n} bajtów",
        "encrypted": "🔒 Dane zaszyfrowane",
        "decrypted": "🔓 Dane odszyfrowane",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Wideo zapisane: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Nie można otworzyć wideo",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Plik przywrócony: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ Nie znaleziono nagłówka",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Nie wpisano klucza szyfrowania.",
    },
    "tr": {
        "choose_lang": "Dil seçin / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Numara girin [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "Ne yapmak istiyorsunuz?",
        "menu_0": "  0 — Talimatları göster",
        "menu_1": "  1 — Dosyayı videoya kodla",
        "menu_2": "  2 — Videoyu dosyaya çöz",
        "menu_3": "  3 — Çıkış",
        "enter_choice": "\n0-3 seçin: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nMenüye dönmek için Enter...",
        "goodbye": "👋 Hoşça kal",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Anahtar yüklendi: {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt bulunamadı, şifreleme kapalı",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 DOSYA KODLAMA",
        "dec_title": "🔓 VİDEO ÇÖZME",
        "file_label": "📄 Dosya: {name}",
        "size_label": "📊 Boyut: {n} bayt",
        "encrypted": "🔒 Veri şifrelendi",
        "decrypted": "🔓 Veri çözüldü",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Video kaydedildi: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Video açılamadı",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ Dosya geri yüklendi: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ Başlık bulunamadı",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Şifreleme anahtarını girmediniz.",
    },
    "it": {
        "choose_lang": "Scegli la lingua / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "Inserisci numero [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "Cosa vuoi fare?",
        "menu_0": "  0 — Mostra istruzioni",
        "menu_1": "  1 — Codifica file in video",
        "menu_2": "  2 — Decodifica video in file",
        "menu_3": "  3 — Esci",
        "enter_choice": "\nScegli 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nPremi Invio per tornare al menu...",
        "goodbye": "👋 Ciao",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 Chiave caricata da {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt non trovato, crittografia disattivata",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 CODIFICA FILE",
        "dec_title": "🔓 DECODIFICA VIDEO",
        "file_label": "📄 File: {name}",
        "size_label": "📊 Dimensione: {n} byte",
        "encrypted": "🔒 Dati crittografati",
        "decrypted": "🔓 Dati decrittografati",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ Video salvato: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ Impossibile aprire il video",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ File ripristinato: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ Intestazione non trovata",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "Non hai inserito la chiave di crittografia.",
    },
    "zh": {
        "choose_lang": "选择语言 / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "输入编号 [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "你想做什么？",
        "menu_0": "  0 — 显示说明",
        "menu_1": "  1 — 将文件编码为视频",
        "menu_2": "  2 — 将视频解码为文件",
        "menu_3": "  3 — 退出",
        "enter_choice": "\n输入 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\n按 Enter 返回菜单...",
        "goodbye": "👋 再见",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 已从 {path} 加载密钥",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ 未找到 key.txt，已禁用加密",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 编码文件",
        "dec_title": "🔓 解码视频",
        "file_label": "📄 文件：{name}",
        "size_label": "📊 大小：{n} 字节",
        "encrypted": "🔒 数据已加密",
        "decrypted": "🔓 数据已解密",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ 视频已保存：{path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ 无法打开视频",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ 文件已恢复：{path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ 未找到头部",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "您未输入加密密钥。",
    },
    "ja": {
        "choose_lang": "言語を選択 / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "番号を入力 [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "何をしますか？",
        "menu_0": "  0 — 説明を表示",
        "menu_1": "  1 — ファイルを動画にエンコード",
        "menu_2": "  2 — 動画をファイルにデコード",
        "menu_3": "  3 — 終了",
        "enter_choice": "\n0-3 を入力: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nEnter でメニューに戻る...",
        "goodbye": "👋 さようなら",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 キーを読み込みました: {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt が見つかりません。暗号化は無効です",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 ファイルをエンコード",
        "dec_title": "🔓 動画をデコード",
        "file_label": "📄 ファイル: {name}",
        "size_label": "📊 サイズ: {n} バイト",
        "encrypted": "🔒 データを暗号化しました",
        "decrypted": "🔓 データを復号しました",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ 動画を保存しました: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ 動画を開けません",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ ファイルを復元しました: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ ヘッダーが見つかりません",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "暗号化キーが入力されていません。",
    },
    "ko": {
        "choose_lang": "언어 선택 / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "번호 입력 [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "무엇을 하시겠습니까?",
        "menu_0": "  0 — 안내 표시",
        "menu_1": "  1 — 파일을 비디오로 인코딩",
        "menu_2": "  2 — 비디오를 파일로 디코딩",
        "menu_3": "  3 — 종료",
        "enter_choice": "\n0-3 입력: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nEnter를 눌러 메뉴로 돌아가기...",
        "goodbye": "👋 안녕히 가세요",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 키 로드됨: {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt를 찾을 수 없음, 암호화 비활성화",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 파일 인코딩",
        "dec_title": "🔓 비디오 디코딩",
        "file_label": "📄 파일: {name}",
        "size_label": "📊 크기: {n} 바이트",
        "encrypted": "🔒 데이터 암호화됨",
        "decrypted": "🔓 데이터 복호화됨",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ 비디오 저장됨: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ 비디오를 열 수 없습니다",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ 파일 복원됨: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ 헤더를 찾을 수 없습니다",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "암호화 키를 입력하지 않았습니다.",
    },
    "ar": {
        "choose_lang": "اختر اللغة / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "أدخل الرقم [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "ماذا تريد أن تفعل؟",
        "menu_0": "  0 — عرض التعليمات",
        "menu_1": "  1 — ترميز ملف إلى فيديو",
        "menu_2": "  2 — فك ترميز فيديو إلى ملف",
        "menu_3": "  3 — خروج",
        "enter_choice": "\nاختر 0-3: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nاضغط Enter للعودة إلى القائمة...",
        "goodbye": "👋 وداعًا",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 تم تحميل المفتاح من {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ لم يتم العثور على key.txt، تم تعطيل التشفير",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 ترميز الملف",
        "dec_title": "🔓 فك ترميز الفيديو",
        "file_label": "📄 الملف: {name}",
        "size_label": "📊 الحجم: {n} بايت",
        "encrypted": "🔒 تم تشفير البيانات",
        "decrypted": "🔓 تم فك تشفير البيانات",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ تم حفظ الفيديو: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ تعذر فتح الفيديو",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ تم استعادة الملف: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ لم يتم العثور على الرأس",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "لم تُدخل مفتاح التشفير.",
    },
    "hi": {
        "choose_lang": "भाषा चुनें / Choose language:",
        "lang_opt": "  1 — Українська\n  2 — English\n  3 — Русский",
        "lang_prompt": "नंबर दर्ज करें [1]: ",
        "title": "🗂️ YouTube File Storage (6 FPS)",
        "menu_prompt": "आप क्या करना चाहते हैं?",
        "menu_0": "  0 — निर्देश दिखाएँ",
        "menu_1": "  1 — फ़ाइल को वीडियो में एन्कोड करें",
        "menu_2": "  2 — वीडियो को फ़ाइल में डिकोड करें",
        "menu_3": "  3 — बाहर निकलें",
        "enter_choice": "\n0-3 चुनें: ",
        "instr_title": "INSTRUCTIONS",
        "instr_body": (
            "How it works:\n"
            "  • The program converts any file into a video (MP4) and back.\n"
            "  • Data is encoded as colored blocks (16 colors = 4 bits per block).\n"
            "  • Optional authenticated encryption with a key.\n\n"
            "File selection (IMPORTANT):\n"
            "  • The program does NOT guess files on its own.\n"
            "  • For encoding you must EXPLICITLY choose an input file (paste a path or open the file picker).\n"
            "  • For decoding you must explicitly choose the video and the output folder.\n"
            "  • If a default file is found in the current folder (input.* / output.mp4 / key.txt),\n"
            "    the program will only suggest it — you decide.\n\n"
            "Default auto-detection (suggestion only):\n"
            "  • Key: key.txt in the launch folder (suggested if present).\n"
            "  • Input file for encoding: first suitable file in the launch folder (suggested).\n"
            "  • Output video: output.mp4 (suggested).\n\n"
            "Tips:\n"
            "  • Install ffmpeg for reliable MP4 output.\n"
            "  • Do not alter format parameters, or compatibility will break.\n"
            "  • On Windows you can drag & drop a file into the terminal to paste its path."
        ),
        "press_enter": "\nमेनू पर लौटने के लिए Enter दबाएँ...",
        "goodbye": "👋 अलविदा",
        "unknown_choice": "❌ Unknown choice: {choice}",
        "file_not_found": "❌ File not found or it is a directory: {path}",
        "video_not_found": "❌ Video file not found: {path}",
        "dir_not_found": "❌ Folder not found: {path}",
        "pick_input": "Enter path to the file to encode (or press Enter to open file picker",
        "pick_input_default": ", Enter with no input = use default [{default}]",
        "pick_input_end": "): ",
        "pick_output": "Enter output video name/path [{default}]: ",
        "pick_video": "Enter path to the video to decode (or press Enter to open file picker",
        "pick_dir": "Enter output folder [{default}]: ",
        "use_default": "Using default: {path}",
        "no_default": "No suitable default file found — please provide a path manually.",
        "picker_fail": "⚠️ File picker unavailable ({err}). Please paste the path manually.",
        "picker_title_in": "Select input file",
        "picker_title_video": "Select video to decode",
        "picker_title_dir": "Select output folder",
        "picker_title_out": "Select where to save the video",
        "key_loaded": "🔑 कुंजी लोड की गई: {path}",
        "key_empty": "⚠️ File {path} is empty",
        "key_not_found": "ℹ️ key.txt नहीं मिला, एन्क्रिप्शन बंद",
        "key_error": "⚠️ Error reading key: {err}",
        "key_prompt": "Enter path to key.txt manually? (Enter = skip / use default): ",
        "enc_title": "🔐 फ़ाइल एन्कोडिंग",
        "dec_title": "🔓 वीडियो डिकोडिंग",
        "file_label": "📄 फ़ाइल: {name}",
        "size_label": "📊 आकार: {n} बाइट",
        "encrypted": "🔒 डेटा एन्क्रिप्ट किया गया",
        "decrypted": "🔓 डेटा डिक्रिप्ट किया गया",
        "no_decrypt": "⚠️ Data not decrypted",
        "header_label": "📋 Header: {header}",
        "total_blocks": "🎨 Total blocks: {n}",
        "eof_blocks": "🏁 EOF marker: {n} blocks",
        "frames_needed": "🎬 Frames needed: {n}",
        "duration": "⏱️  Video duration: {sec:.1f} sec",
        "temp_dir": "📁 Temp folder: {path}",
        "frame_progress": "\n🖼️  Frame {cur}/{total}",
        "shield_frames": "\n🛡️  Creating shield frames...",
        "shield_frame": "  🟦 Shield frame {i}/5",
        "converting": "\n🎞️  Converting to MP4...",
        "ffmpeg_ok": "✅ FFmpeg conversion succeeded",
        "ffmpeg_fail": "⚠️ FFmpeg unavailable, falling back to OpenCV...",
        "tmp_deleted": "🧹 Temp files removed",
        "video_saved": "\n✅ वीडियो सहेजा गया: {path}",
        "video_info": "📊 Size: {size} bytes ({mb:.2f} MB)",
        "frames_info": "🎬 Frames: {n}",
        "dur_info": "⏱️  Duration: {sec:.1f} sec",
        "open_fail": "❌ वीडियो नहीं खोल सका",
        "stat_frames": "📹 Total frames: {n}",
        "stat_fps": "📹 FPS: {fps}",
        "stat_res": "📹 Resolution: {w}x{h}",
        "progress": "  Progress: {cur}/{total} | Speed: {speed:.1f} fps | Cache: {cache:.1f}%",
        "stats": "\n📊 Stats: {blocks} blocks in {sec:.1f} sec",
        "cache_stats": "  🎯 Cache: {hits} hits, {misses} misses",
        "frames_processed": "  🔄 Frames processed: {n}",
        "bytes_got": "📦 Bytes received: {n}",
        "eof_found": "✅ EOF marker found at position {pos}",
        "bytes_after": "📦 Bytes after trim: {n}",
        "eof_not_found": "⚠️ EOF marker not found",
        "header_found": "\n✅ Header found: {name}, size: {size} bytes",
        "restored": "\n✅ फ़ाइल पुनर्स्थापित: {path}",
        "restored_size": "📏 Size: {n} bytes",
        "size_match": "✅ Size matches original",
        "size_mismatch": "⚠️ Size mismatch: {got} != {expected}",
        "header_not_found": "❌ हेडर नहीं मिला",
        "saved_raw": "\n💾 Data saved: {path}",
        "enc_banner": "🎬 YouTube ENCODER (6 FPS)",
        "dec_banner": "🎬 YouTube DECODER",
        "grid_info": "📊 Grid: {bx} x {by} blocks",
        "fps_info": "🎞️  FPS: {fps}",
        "enc_info": "🔐 Encryption: {state}",
        "on": "ON",
        "off": "OFF",
        "key_info": "🔐 Key: {state}",
        "key_yes": "YES",
        "key_no": "NO",
        "key_required": "आपने एन्क्रिप्शन कुंजी दर्ज नहीं की है।",
    },
}


def t(lang, key, **kwargs):
    lang_map = TEXTS.get(lang, TEXTS.get("en", TEXTS["uk"]))
    text = lang_map.get(key, TEXTS.get("en", {}).get(key, TEXTS["uk"].get(key, key)))
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text
 

def _clean_path(p):
    if not p:
        return ""
    p = p.strip().strip('"').strip("'")
    # handle Windows drag-drop with & prefix in PowerShell
    if p.startswith("& "):
        p = p[2:].strip().strip('"').strip("'")
    return p


def pick_file_dialog(title, filetypes=None, save=False, initialdir=None):
    """Open a native file picker. Returns path or '' if unavailable/cancelled."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        try:
            root.attributes('-topmost', True)
        except Exception:
            pass
        if save:
            path = filedialog.asksaveasfilename(title=title, initialdir=initialdir or os.getcwd(),
                                                defaultextension=".mp4",
                                                filetypes=filetypes or [("MP4 video", "*.mp4"), ("All files", "*.*")])
        else:
            path = filedialog.askopenfilename(title=title, initialdir=initialdir or os.getcwd(),
                                              filetypes=filetypes or [("All files", "*.*")])
        root.destroy()
        return path or ""
    except Exception:
        return ""


def pick_folder_dialog(title, initialdir=None):
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        try:
            root.attributes('-topmost', True)
        except Exception:
            pass
        path = filedialog.askdirectory(title=title, initialdir=initialdir or os.getcwd())
        root.destroy()
        return path or ""
    except Exception:
        return ""


def find_default_input(cwd=None):
    """Find a plausible default input file in cwd (not the script, not key, not output mp4)."""
    cwd = cwd or os.getcwd()
    skip_names = {"key.txt"}
    skip_ext = {".py", ".pyc", ".pyo", ".md"}
    candidates = []
    try:
        for name in os.listdir(cwd):
            full = os.path.join(cwd, name)
            if not os.path.isfile(full):
                continue
            low = name.lower()
            if low in skip_names:
                continue
            _, ext = os.path.splitext(low)
            if ext in skip_ext:
                continue
            # skip obvious output videos
            if low == "output.mp4":
                continue
            candidates.append(full)
    except Exception:
        return None
    if not candidates:
        return None
    # prefer non-mp4 files as input for encoding
    non_mp4 = [p for p in candidates if not p.lower().endswith(".mp4")]
    pool = non_mp4 if non_mp4 else candidates
    pool.sort(key=lambda p: os.path.getmtime(p), reverse=True)
    return pool[0]


def find_default_video(cwd=None):
    cwd = cwd or os.getcwd()
    # prefer output.mp4, else newest mp4
    out = os.path.join(cwd, "output.mp4")
    if os.path.isfile(out):
        return out
    mp4s = []
    try:
        for name in os.listdir(cwd):
            full = os.path.join(cwd, name)
            if os.path.isfile(full) and name.lower().endswith('.mp4'):
                mp4s.append(full)
    except Exception:
        return None
    if not mp4s:
        return None
    mp4s.sort(key=lambda p: os.path.getmtime(p), reverse=True)
    return mp4s[0]

# =========================
# Encryption (authenticated)
# PBKDF2-HMAC-SHA256 key derivation + HMAC-SHA256 keystream + HMAC-SHA256 MAC
# (Encrypt-then-MAC). Uses only Python stdlib.
# =========================
MAGIC = b"YFSE"
VERSION = b"\x01"
SALT_LEN = 16
NONCE_LEN = 16
TAG_LEN = 32
PBKDF2_ITERS = 200_000


def _derive_keys(password: str, salt: bytes):
    dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, PBKDF2_ITERS, dklen=64)
    return dk[:32], dk[32:]


def encrypt_bytes(data: bytes, password: str) -> bytes:
    if not password:
        return data
    salt = secrets.token_bytes(SALT_LEN)
    nonce = secrets.token_bytes(NONCE_LEN)
    enc_key, mac_key = _derive_keys(password, salt)
    out = bytearray(len(data))
    counter = 0
    pos = 0
    while pos < len(data):
        block = hmac.new(enc_key, nonce + struct.pack('>Q', counter), hashlib.sha256).digest()
        n = min(len(block), len(data) - pos)
        for i in range(n):
            out[pos + i] = data[pos + i] ^ block[i]
        pos += n
        counter += 1
    ciphertext = bytes(out)
    tag = hmac.new(mac_key, MAGIC + VERSION + salt + nonce + ciphertext, hashlib.sha256).digest()
    return MAGIC + VERSION + salt + nonce + tag + ciphertext


def decrypt_bytes(blob: bytes, password: str) -> bytes:
    header_len = 4 + 1 + SALT_LEN + NONCE_LEN + TAG_LEN
    if len(blob) >= header_len and blob[:4] == MAGIC and blob[4:5] == VERSION:
        salt = blob[5:5 + SALT_LEN]
        nonce = blob[5 + SALT_LEN:5 + SALT_LEN + NONCE_LEN]
        tag = blob[5 + SALT_LEN + NONCE_LEN:header_len]
        ciphertext = blob[header_len:]
        enc_key, mac_key = _derive_keys(password, salt)
        expected = hmac.new(mac_key, MAGIC + VERSION + salt + nonce + ciphertext, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, expected):
            raise ValueError('Wrong key or corrupted data')
        out = bytearray(len(ciphertext))
        counter = 0
        pos = 0
        while pos < len(ciphertext):
            block = hmac.new(enc_key, nonce + struct.pack('>Q', counter), hashlib.sha256).digest()
            n = min(len(block), len(ciphertext) - pos)
            for i in range(n):
                out[pos + i] = ciphertext[pos + i] ^ block[i]
            pos += n
            counter += 1
        return bytes(out)
    # Legacy XOR fallback for old files
    if not password:
        return blob
    key_bytes = password.encode()
    res = bytearray(len(blob))
    for i, b in enumerate(blob):
        res[i] = b ^ key_bytes[i % len(key_bytes)]
    return bytes(res)


class YouTubeEncoder:
    def __init__(self, key=None, lang='uk'):
        self.lang = lang
        self.width = 1920
        self.height = 1080
        self.fps = 6  # ЗМІНЕНО: тепер 6 кадрів за секунду
        
        # Параметри
        self.block_height = 16
        self.block_width = 24
        self.spacing = 4
        
        # Ключ шифрування
        self.key = key
        self.use_encryption = key is not None
        
        # 16 кольорів
        self.colors = {
            '0000': (255, 0, 0),      # Яскраво-синій
            '0001': (0, 255, 0),      # Яскраво-зелений
            '0010': (0, 0, 255),      # Яскраво-червоний
            '0011': (255, 255, 0),    # Жовтий
            '0100': (255, 0, 255),    # Пурпурний
            '0101': (0, 255, 255),    # Блакитний
            '0110': (255, 128, 0),    # Помаранчевий
            '0111': (128, 0, 255),    # Фіолетовий
            '1000': (0, 128, 128),    # Бірюзовий
            '1001': (128, 128, 0),    # Оливковий
            '1010': (128, 0, 128),    # Темно-пурпурний
            '1011': (0, 128, 0),      # Темно-зелений
            '1100': (128, 0, 0),      # Бордовий
            '1101': (0, 0, 128),      # Темно-синій
            '1110': (192, 192, 192),  # Світло-сірий
            '1111': (255, 255, 255)   # Білий
        }
        
        # Маркери по кутах
        self.marker_size = 80
        
        # Розрахунок сітки
        self.blocks_x = (self.width - 2*self.marker_size) // (self.block_width + self.spacing)
        self.blocks_y = (self.height - 2*self.marker_size) // (self.block_height + self.spacing)
        self.blocks_per_region = self.blocks_x * self.blocks_y
        self.blocks_per_frame = self.blocks_per_region * 3
        
        # Маркер кінця
        self.eof_marker = "█" * 64
        self.eof_bytes = self.eof_marker.encode('utf-8')
        
        print("="*60)
        print(t(self.lang, 'enc_banner'))
        print("="*60)
        print(t(self.lang, 'grid_info', bx=self.blocks_x, by=self.blocks_y))
        print(t(self.lang, 'fps_info', fps=self.fps))
        print(t(self.lang, 'enc_info', state=t(self.lang, 'on') if self.use_encryption else t(self.lang, 'off')))
    
    def _encrypt_data(self, data):
        """Шифрування даних (автентифіковане)"""
        if not self.use_encryption:
            return data
        return encrypt_bytes(data, self.key)
    
    def _draw_markers(self, frame):
        cv2.rectangle(frame, (0, 0), (self.marker_size, self.marker_size), (255, 255, 255), -1)
        cv2.rectangle(frame, (self.width-self.marker_size, 0), (self.width, self.marker_size), (255, 255, 255), -1)
        cv2.rectangle(frame, (0, self.height-self.marker_size), (self.marker_size, self.height), (255, 255, 255), -1)
        cv2.rectangle(frame, (self.width-self.marker_size, self.height-self.marker_size), (self.width, self.height), (255, 255, 255), -1)

        cv2.rectangle(frame, (0, 0), (self.marker_size, self.marker_size), (0, 0, 0), 2)
        cv2.rectangle(frame, (self.width-self.marker_size, 0), (self.width, self.marker_size), (0, 0, 0), 2)
        cv2.rectangle(frame, (0, self.height-self.marker_size), (self.marker_size, self.height), (0, 0, 0), 2)
        cv2.rectangle(frame, (self.width-self.marker_size, self.height-self.marker_size), (self.width, self.height), (0, 0, 0), 2)
        return frame

    def _draw_enc_marker(self, frame):
        # Red (BGR 40,40,220) = encrypted, Green (BGR 80,200,40) = not encrypted.
        # Placed inside top-left corner marker; does not affect data blocks.
        color = (40, 40, 220) if self.use_encryption else (80, 200, 40)
        cv2.rectangle(frame, (10, 10), (38, 38), color, -1)
        return frame
    
    def _draw_block(self, frame, x, y, color):
        """Малює один блок"""
        x1 = self.marker_size + x * (self.block_width + self.spacing)
        y1 = self.marker_size + y * (self.block_height + self.spacing)
        x2 = x1 + self.block_width
        y2 = y1 + self.block_height
        
        if x2 > self.width - self.marker_size or y2 > self.height - self.marker_size:
            return False
        
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, -1)
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 1)
        return True
    
    def _bits_to_color(self, bits):
        """4 біти -> колір"""
        while len(bits) < 4:
            bits = '0' + bits
        return self.colors.get(bits, (255, 0, 0))
    
    def _data_to_blocks(self, data):
        """Конвертує дані у 4-бітні блоки"""
        all_bits = []
        for byte in data:
            for i in range(7, -1, -1):
                all_bits.append(str((byte >> i) & 1))
        
        while len(all_bits) % 4 != 0:
            all_bits.append('0')
        
        blocks = [''.join(all_bits[i:i+4]) for i in range(0, len(all_bits), 4)]
        return blocks
    
    def encode(self, input_file, output_file):
        """Кодує файл у відео з опціональним шифруванням"""
        
        print(f"\n{t(self.lang, 'enc_title')}")
        print("-" * 40)
        
        if not os.path.isfile(input_file):
            print(t(self.lang, 'file_not_found', path=input_file))
            return False
        
        # Читаємо файл
        with open(input_file, 'rb') as f:
            data = f.read()
        
        print(t(self.lang, 'file_label', name=input_file))
        print(t(self.lang, 'size_label', n=len(data)))
        
        # Шифруємо дані, якщо потрібно
        if self.use_encryption:
            encrypted_data = self._encrypt_data(data)
            print(t(self.lang, 'encrypted'))
        else:
            encrypted_data = data
        
        # Створюємо заголовок
        header = f"FILE:{os.path.basename(input_file)}:SIZE:{len(data)}|"
        header_bytes = header.encode('latin-1')
        print(t(self.lang, 'header_label', header=header))
        
        # Конвертуємо у блоки
        header_blocks = self._data_to_blocks(header_bytes)
        data_blocks = self._data_to_blocks(encrypted_data)
        eof_blocks = self._data_to_blocks(self.eof_bytes)
        all_blocks = header_blocks + data_blocks + eof_blocks
        
        print(t(self.lang, 'total_blocks', n=len(all_blocks)))
        print(t(self.lang, 'eof_blocks', n=len(eof_blocks)))
        
        # Розраховуємо кількість кадрів
        frames_needed = math.ceil(len(all_blocks) / self.blocks_per_region)
        # Додаємо 5 захисних кадрів
        frames_needed += 5
        print(t(self.lang, 'frames_needed', n=frames_needed))
        print(t(self.lang, 'duration', sec=frames_needed/self.fps))
        
        # Створюємо тимчасову папку
        temp_dir = tempfile.mkdtemp()
        print(t(self.lang, 'temp_dir', path=temp_dir))
        
        # Створюємо кадри
        for frame_num in range(frames_needed - 5):
            print(t(self.lang, 'frame_progress', cur=frame_num + 1, total=frames_needed))
            
            frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            frame = self._draw_markers(frame)
            frame = self._draw_enc_marker(frame)
            
            start_idx = frame_num * self.blocks_per_region
            end_idx = min(start_idx + self.blocks_per_region, len(all_blocks))
            frame_blocks = all_blocks[start_idx:end_idx]
            
            # Основні блоки
            for idx, bits in enumerate(frame_blocks):
                y = idx // self.blocks_x
                x = idx % self.blocks_x
                if y < self.blocks_y:
                    color = self._bits_to_color(bits)
                    self._draw_block(frame, x, y, color)
            
            # Резерв 1
            for idx, bits in enumerate(frame_blocks):
                y = idx // self.blocks_x
                x = idx % self.blocks_x + self.blocks_x
                if x < self.blocks_x * 2 and y < self.blocks_y:
                    color = self._bits_to_color(bits)
                    self._draw_block(frame, x, y, color)
            
            # Резерв 2
            for idx, bits in enumerate(frame_blocks):
                y = idx // self.blocks_x + self.blocks_y
                x = idx % self.blocks_x
                if x < self.blocks_x and y < self.blocks_y * 2:
                    color = self._bits_to_color(bits)
                    self._draw_block(frame, x, y, color)
            
            # Зберігаємо кадр
            frame_file = os.path.join(temp_dir, f"frame_{frame_num:05d}.png")
            cv2.imwrite(frame_file, frame)
        
        # Створюємо захисні кадри (синій фон)
        print(t(self.lang, 'shield_frames'))
        for i in range(5):
            frame_num = frames_needed - 5 + i
            frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            frame = self._draw_markers(frame)
            frame = self._draw_enc_marker(frame)
            for y in range(self.blocks_y * 2):
                for x in range(self.blocks_x * 2):
                    self._draw_block(frame, x, y, (255, 0, 0))
            frame_file = os.path.join(temp_dir, f"frame_{frame_num:05d}.png")
            cv2.imwrite(frame_file, frame)
            print(t(self.lang, 'shield_frame', i=i+1))
        
        # Конвертуємо в MP4
        print(t(self.lang, 'converting'))
        
        try:
            subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
            
            cmd = [
                'ffmpeg',
                '-framerate', str(self.fps),
                '-i', os.path.join(temp_dir, 'frame_%05d.png'),
                '-c:v', 'libx264',
                '-preset', 'slow',
                '-crf', '23',
                '-pix_fmt', 'yuv420p',
                '-an',
                '-movflags', '+faststart',
                '-y',
                output_file
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            print(t(self.lang, 'ffmpeg_ok'))
            
        except Exception as e:
            print(t(self.lang, 'ffmpeg_fail'))
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_file, fourcc, self.fps, (self.width, self.height))
            
            for frame_num in range(frames_needed):
                frame_file = os.path.join(temp_dir, f"frame_{frame_num:05d}.png")
                frame = cv2.imread(frame_file)
                if frame is not None:
                    out.write(frame)
            out.release()
        
        # Видаляємо тимчасові файли
        shutil.rmtree(temp_dir)
        print(t(self.lang, 'tmp_deleted'))
        
        if os.path.exists(output_file):
            size = os.path.getsize(output_file)
            print(t(self.lang, 'video_saved', path=output_file))
            print(t(self.lang, 'video_info', size=size, mb=size/1024/1024))
            print(t(self.lang, 'frames_info', n=frames_needed))
            print(t(self.lang, 'dur_info', sec=frames_needed/self.fps))
            return True
        return False


class YouTubeDecoder:
    def __init__(self, key=None, lang='uk'):
        self.lang = lang
        self.width = 1920
        self.height = 1080
        self.block_height = 16
        self.block_width = 24
        self.spacing = 4
        self.marker_size = 80
        
        # Ключ шифрування
        self.key = key
        
        # 16 кольорів
        self.colors = {
            '0000': (255, 0, 0),
            '0001': (0, 255, 0),
            '0010': (0, 0, 255),
            '0011': (255, 255, 0),
            '0100': (255, 0, 255),
            '0101': (0, 255, 255),
            '0110': (255, 128, 0),
            '0111': (128, 0, 255),
            '1000': (0, 128, 128),
            '1001': (128, 128, 0),
            '1010': (128, 0, 128),
            '1011': (0, 128, 0),
            '1100': (128, 0, 0),
            '1101': (0, 0, 128),
            '1110': (192, 192, 192),
            '1111': (255, 255, 255)
        }
        
        # Оптимізації
        self.color_values = np.array(list(self.colors.values()), dtype=np.int32)
        self.color_keys = list(self.colors.keys())
        self.color_cache = {}
        self.cache_hits = 0
        self.cache_misses = 0
        
        # Розрахунок сітки
        self.blocks_x = (self.width - 2*self.marker_size) // (self.block_width + self.spacing)
        self.blocks_y = (self.height - 2*self.marker_size) // (self.block_height + self.spacing)
        self.blocks_per_region = self.blocks_x * self.blocks_y
        
        # Попереднє обчислення координат
        self._precompute_coordinates()
        
        print("="*60)
        print(t(self.lang, 'dec_banner'))
        print("="*60)
        print(t(self.lang, 'grid_info', bx=self.blocks_x, by=self.blocks_y))
        print(t(self.lang, 'key_info', state=t(self.lang, 'key_yes') if self.key else t(self.lang, 'key_no')))
    
    def _precompute_coordinates(self):
        """Попередньо обчислює координати блоків"""
        self.block_coords = []
        for idx in range(self.blocks_per_region):
            y = idx // self.blocks_x
            x = idx % self.blocks_x
            if y < self.blocks_y:
                cx = self.marker_size + x * (self.block_width + self.spacing) + self.block_width // 2
                cy = self.marker_size + y * (self.block_height + self.spacing) + self.block_height // 2
                self.block_coords.append((cx, cy))
    
    def _read_enc_marker(self, frame):
        # Sample the small marker in top-left corner (BGR frame).
        h, w = frame.shape[:2]
        samples = []
        for dy in range(14, 35, 4):
            for dx in range(14, 35, 4):
                if dy < h and dx < w:
                    b, g, r = frame[dy, dx]
                    samples.append((int(r), int(g), int(b)))
        if not samples:
            return None
        ar = sum(x[0] for x in samples) / len(samples)
        ag = sum(x[1] for x in samples) / len(samples)
        ab = sum(x[2] for x in samples) / len(samples)
        if ar > 130 and ar > ag + 25 and ar > ab + 25:
            return True
        if ag > 120 and ag > ar + 20:
            return False
        return None

    def _decrypt_data(self, data):
        """Дешифрування даних (з перевіркою цілісності)"""
        if not self.key:
            return data
        return decrypt_bytes(data, self.key)
    
    def _color_to_bits_fast(self, color):
        """Оптимізований пошук кольору"""
        color_key = (color[0], color[1], color[2])
        
        if color_key in self.color_cache:
            self.cache_hits += 1
            return self.color_cache[color_key]
        
        self.cache_misses += 1
        
        # Швидка перевірка на синій фон
        if color[0] > 200 and color[1] < 50 and color[2] < 50:
            self.color_cache[color_key] = '0000'
            return '0000'
        
        # NumPy векторизація
        color_arr = np.array([color[0], color[1], color[2]], dtype=np.int32)
        distances = np.sum((self.color_values - color_arr) ** 2, axis=1)
        best_idx = np.argmin(distances)
        result = self.color_keys[best_idx]
        
        self.color_cache[color_key] = result
        return result
    
    def decode_frame_fast(self, frame):
        """Швидке декодування одного кадру з масштабуванням"""
        # Примусове масштабування до оригінального розміру
        if frame.shape[1] != self.width or frame.shape[0] != self.height:
            frame = cv2.resize(frame, (self.width, self.height), 
                              interpolation=cv2.INTER_NEAREST)
        
        blocks = []
        h, w = frame.shape[:2]
        
        for cx, cy in self.block_coords:
            if cx < w and cy < h:
                color = frame[cy, cx]
                bits = self._color_to_bits_fast(color)
                blocks.append(bits)
            else:
                blocks.append('0000')
        
        return blocks
    
    def _blocks_to_bytes(self, blocks):
        """4-бітні блоки -> байти"""
        all_bits = ''.join(blocks)
        bytes_data = bytearray()
        
        for i in range(0, len(all_bits) - 7, 8):
            byte_str = all_bits[i:i+8]
            if len(byte_str) == 8:
                try:
                    byte = int(byte_str, 2)
                    bytes_data.append(byte)
                except:
                    bytes_data.append(0)
        
        return bytes_data
    
    def _find_eof_marker(self, data):
        """Пошук маркера кінця █████... у даних"""
        eof_bytes = b'\xe2\x96\x88' * 64
        
        for i in range(len(data) - len(eof_bytes)):
            if data[i:i+len(eof_bytes)] == eof_bytes:
                return i
        return -1
    
    def decode(self, video_file, output_dir='.'):
        """Декодує відео"""
        
        print(f"\n{t(self.lang, 'dec_title')}")
        print("-" * 40)
        
        if not os.path.exists(video_file):
            print(t(self.lang, 'video_not_found', path=video_file))
            return False
        
        cap = cv2.VideoCapture(video_file)
        if not cap.isOpened():
            print(t(self.lang, 'open_fail'))
            return False
        
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(t(self.lang, 'stat_frames', n=total_frames))
        print(t(self.lang, 'stat_fps', fps=fps))
        print(t(self.lang, 'stat_res', w=width, h=height))
        
        # Скидання статистики
        self.cache_hits = 0
        self.cache_misses = 0
        start_time = cv2.getTickCount()
        
        # Збір блоків
        all_blocks = []
        frames_processed = 0
        
        for frame_num in range(total_frames):
            ret, frame = cap.read()
            if not ret:
                break

            if frame_num == 0:
                enc_marked = self._read_enc_marker(frame)
                if enc_marked is True and not self.key:
                    cap.release()
                    print(t(self.lang, 'key_required'))
                    return False

            frames_processed += 1
            
            # Прогрес
            if frame_num % 100 == 0:
                elapsed = (cv2.getTickCount() - start_time) / cv2.getTickFrequency()
                speed = frames_processed / elapsed if elapsed > 0 else 0
                cache_ratio = (self.cache_hits / (self.cache_hits + self.cache_misses) * 100) if (self.cache_hits + self.cache_misses) > 0 else 0
                print(t(self.lang, 'progress', cur=frame_num, total=total_frames, speed=speed, cache=cache_ratio))
            
            # Декодування кадру з масштабуванням
            frame_blocks = self.decode_frame_fast(frame)
            all_blocks.extend(frame_blocks)
        
        cap.release()
        
        # Статистика
        elapsed = (cv2.getTickCount() - start_time) / cv2.getTickFrequency()
        print(t(self.lang, 'stats', blocks=len(all_blocks), sec=elapsed))
        print(t(self.lang, 'cache_stats', hits=self.cache_hits, misses=self.cache_misses))
        print(t(self.lang, 'frames_processed', n=frames_processed))
        
        # Конвертація в байти
        bytes_data = self._blocks_to_bytes(all_blocks)
        print(t(self.lang, 'bytes_got', n=len(bytes_data)))
        
        # Пошук маркера кінця
        eof_pos = self._find_eof_marker(bytes_data)
        if eof_pos > 0:
            bytes_data = bytes_data[:eof_pos]
            print(t(self.lang, 'eof_found', pos=eof_pos))
            print(t(self.lang, 'bytes_after', n=len(bytes_data)))
        else:
            print(t(self.lang, 'eof_not_found'))
        
        # Пошук заголовка
        data_str = bytes_data[:1000].decode('latin-1', errors='ignore')
        pattern = r'FILE:([^:]+):SIZE:(\d+)\|'
        match = re.search(pattern, data_str)
        
        if match:
            filename = match.group(1)
            filesize = int(match.group(2))
            
            print(t(self.lang, 'header_found', name=filename, size=filesize))
            
            header_str = match.group(0)
            header_bytes = header_str.encode('latin-1')
            header_pos = bytes_data.find(header_bytes)
            
            if header_pos >= 0:
                # Витягуємо зашифровані дані
                encrypted_data = bytes_data[header_pos + len(header_bytes):]  # EOF already trimmed
                
                # Розшифровуємо, якщо є ключ
                

                # If encrypted but no key provided, stop with clear message
                if (not self.key and len(encrypted_data) >= 5 and encrypted_data[:4] == b'YFSE' and encrypted_data[4:5] == b'\x01'):
                    print(t(self.lang, 'key_required'))
                    return False
                if self.key:
                    try:
                        file_data = self._decrypt_data(encrypted_data)
                        print(t(self.lang, 'decrypted'))
                    except Exception as e:
                        print(f"Error: {e}")
                        return False
                else:
                    file_data = encrypted_data

                # Trim to declared original size
                if len(file_data) > filesize:
                    file_data = file_data[:filesize]
                
                # Зберігаємо файл
                output_path = os.path.join(output_dir, filename)
                counter = 1
                base, ext = os.path.splitext(filename)
                while os.path.exists(output_path):
                    output_path = os.path.join(output_dir, f"{base}_{counter}{ext}")
                    counter += 1
                
                with open(output_path, 'wb') as f:
                    f.write(file_data)
                
                print(t(self.lang, 'restored', path=output_path))
                print(t(self.lang, 'restored_size', n=len(file_data)))
                
                # Перевірка розміру
                if len(file_data) == filesize:
                    print(t(self.lang, 'size_match'))
                else:
                    print(t(self.lang, 'size_mismatch', got=len(file_data), expected=filesize))
                
                return True
        else:
            print(t(self.lang, 'header_not_found'))
        
        # Якщо не знайшли заголовок
        output_path = os.path.join(output_dir, "decoded_data.bin")
        with open(output_path, 'wb') as f:
            f.write(bytes_data)
        print(t(self.lang, 'saved_raw', path=output_path))
        return False



def read_key_from_file(key_file='key.txt', lang='uk'):
    """Reads key from key.txt (or provided path)."""
    try:
        if os.path.exists(key_file):
            with open(key_file, 'r', encoding='utf-8') as f:
                key = f.read().strip()
                if key:
                    print(t(lang, 'key_loaded', path=key_file))
                    return key
                else:
                    print(t(lang, 'key_empty', path=key_file))
        else:
            if key_file == 'key.txt':
                print(t(lang, 'key_not_found'))
            else:
                print(t(lang, 'file_not_found', path=key_file))
    except Exception as e:
        print(t(lang, 'key_error', err=e))
    return None


def prompt_path(lang, label, default=None, picker_title=None, picker_kind='file', filetypes=None, save=False, allow_dir=False):
    """
    Ask user for a path. User can:
      - paste/type a path
      - press Enter to accept default (if provided)
      - type 'p' to open a file/folder picker (when available)
    Returns cleaned path string or ''.
    """
    while True:
        if default:
            prompt = f"{label} [Enter={default}, p=picker]: "
        else:
            prompt = f"{label} [p=picker]: "
        raw = input(prompt)
        val = _clean_path(raw)

        if not val:
            if default:
                print(t(lang, 'use_default', path=default))
                return default
            # no default -> try picker
            val = 'p'

        if val.lower() == 'p':
            title = picker_title or 'Select'
            picked = ''
            if picker_kind == 'dir' or allow_dir:
                picked = pick_folder_dialog(title)
            else:
                picked = pick_file_dialog(title, filetypes=filetypes, save=save)
            if picked:
                print(t(lang, 'use_default', path=picked))
                return picked
            else:
                print(t(lang, 'picker_fail', err='cancelled/unavailable'))
                if default:
                    # let them try again or accept default
                    continue
                # ask again
                retry = input("Path: ").strip()
                retry = _clean_path(retry)
                if retry:
                    return retry
                continue

        return val


def choose_language():
    langs = ['uk','en','ru','es','fr','de','pt','pl','tr','it','zh','ja','ko','ar','hi']
    names = {
        'uk':'Українська','en':'English','ru':'Русский','es':'Español','fr':'Français','de':'Deutsch',
        'pt':'Português','pl':'Polski','tr':'Türkçe','it':'Italiano','zh':'中文','ja':'日本語','ko':'한국어','ar':'العربية','hi':'हिन्दी'
    }
    print('Choose language / Оберіть мову:')
    for i, code in enumerate(langs, 1):
        print(f"  {i:2d} - {names.get(code, code)} ({code})")
    choice = input('Enter number [1]: ').strip()
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(langs):
            return langs[idx]
    except Exception:
        pass
    return 'uk'


def print_instruction(lang):
    print("\n" + "=" * 60)
    print(t(lang, 'instr_title'))
    print("=" * 60)
    print(t(lang, 'instr_body'))
    print("=" * 60)


def resolve_encode_paths(lang):
    """Explicitly ask user for input and output paths."""
    cwd = os.getcwd()
    default_in = find_default_input(cwd)

    # Input file (explicit)
    if default_in:
        print(f"\n({t(lang, 'use_default', path=default_in)})")
        inp_prompt = t(lang, 'pick_input') + t(lang, 'pick_input_default', default=os.path.basename(default_in)) + t(lang, 'pick_input_end')
    else:
        print(f"\n({t(lang, 'no_default')})")
        inp_prompt = t(lang, 'pick_input') + t(lang, 'pick_input_end')

    input_file = prompt_path(
        lang,
        inp_prompt,
        default=default_in,
        picker_title=t(lang, 'picker_title_in'),
        picker_kind='file',
        filetypes=[("All files", "*.*")],
    )
    input_file = _clean_path(input_file)
    if not input_file or not os.path.isfile(input_file):
        print(t(lang, 'file_not_found', path=input_file))
        return None, None

    # Output file (explicit, but default suggested)
    default_out = os.path.join(cwd, "output.mp4")
    out_prompt = t(lang, 'pick_output', default="output.mp4")
    output_file = prompt_path(
        lang,
        out_prompt,
        default=default_out,
        picker_title=t(lang, 'picker_title_out'),
        picker_kind='file',
        filetypes=[("MP4 video", "*.mp4"), ("All files", "*.*")],
        save=True,
    )
    output_file = _clean_path(output_file)
    if not output_file:
        output_file = default_out
    # if user gave just a name, put it in cwd
    if not os.path.isabs(output_file) and not os.path.dirname(output_file):
        output_file = os.path.join(cwd, output_file)
    if not output_file.lower().endswith('.mp4'):
        output_file = output_file + '.mp4'
    return input_file, output_file


def resolve_decode_paths(lang):
    cwd = os.getcwd()
    default_vid = find_default_video(cwd)

    if default_vid:
        print(f"\n({t(lang, 'use_default', path=default_vid)})")
        vid_prompt = t(lang, 'pick_video') + t(lang, 'pick_input_default', default=os.path.basename(default_vid)) + t(lang, 'pick_input_end')
    else:
        print(f"\n({t(lang, 'no_default')})")
        vid_prompt = t(lang, 'pick_video') + t(lang, 'pick_input_end')

    video_file = prompt_path(
        lang,
        vid_prompt,
        default=default_vid,
        picker_title=t(lang, 'picker_title_video'),
        picker_kind='file',
        filetypes=[("MP4 video", "*.mp4"), ("All files", "*.*")],
    )
    video_file = _clean_path(video_file)
    if not video_file or not os.path.isfile(video_file):
        print(t(lang, 'video_not_found', path=video_file))
        return None, None

    default_dir = cwd
    dir_prompt = t(lang, 'pick_dir', default='.')
    output_dir = prompt_path(
        lang,
        dir_prompt,
        default=default_dir,
        picker_title=t(lang, 'picker_title_dir'),
        picker_kind='dir',
    )
    output_dir = _clean_path(output_dir) or default_dir
    if not os.path.isdir(output_dir):
        print(t(lang, 'dir_not_found', path=output_dir))
        return None, None
    return video_file, output_dir

def generate_key_text(length=24):
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%^*_-"
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def load_key_interactive(lang, cwd=None):
    cwd = cwd or os.getcwd()
    default_key = os.path.join(cwd, 'key.txt')

    prompts = {
        'uk': "Ключ: Enter=без ключа, g=згенерувати, p=вибрати файл ключа, або введіть ключ: ",
        'en': "Key: Enter=no key, g=generate, p=pick key file, or type key: ",
        'ru': "Ключ: Enter=без ключа, g=сгенерировать, p=выбрать файл ключа, или введите ключ: ",
    }
    save_prompts = {
        'uk': "Зберегти ключ у файл? (шлях або Enter=ні): ",
        'en': "Save key to file? (path or Enter=no): ",
        'ru': "Сохранить ключ в файл? (путь или Enter=нет): ",
    }

    ans = input(prompts.get(lang, prompts['en'])).strip()
    if not ans:
        # Try default key.txt silently (suggestion)
        key = read_key_from_file(default_key, lang=lang)
        return key

    if ans.lower() == 'g':
        key = generate_key_text(24)
        print(f"KEY: {key}")
        save_path = input(save_prompts.get(lang, save_prompts['en'])).strip()
        save_path = _clean_path(save_path)
        if save_path:
            try:
                with open(save_path, 'w', encoding='utf-8') as f:
                    f.write(key)
                print(f"Saved: {save_path}")
            except Exception as e:
                print(f"Error: {e}")
        return key

    if ans.lower() == 'p':
        picked = pick_file_dialog('Select key file', filetypes=[('Text files', '*.txt'), ('All files', '*.*')])
        if picked:
            return read_key_from_file(picked, lang=lang)
        return None

    # Treat as literal key or path to existing key file
    cleaned = _clean_path(ans)
    if cleaned and os.path.isfile(cleaned) and os.path.basename(cleaned).lower().endswith('.txt') and len(ans) < 260:
        # If it's an existing txt path, ask? keep simple: load as key file
        return read_key_from_file(cleaned, lang=lang)
    return ans


def main():
    lang = choose_language()

    # CLI mode (backward compatible)
    if len(sys.argv) >= 2:
        cmd = sys.argv[1].lower()
        if cmd in ('encode', 'decode'):
            key = read_key_from_file('key.txt', lang=lang)
            if cmd == 'encode':
                if len(sys.argv) < 3:
                    print("Usage: python Converter.py encode <file> [output.mp4] [key.txt]")
                    return
                input_file = sys.argv[2]
                output = sys.argv[3] if len(sys.argv) > 3 else 'output.mp4'
                if len(sys.argv) > 4:
                    key = read_key_from_file(sys.argv[4], lang=lang) or key
                encoder = YouTubeEncoder(key, lang=lang)
                encoder.encode(input_file, output)
                return
            elif cmd == 'decode':
                if len(sys.argv) < 3:
                    print("Usage: python Converter.py decode <video> [output_dir] [key.txt]")
                    return
                video_file = sys.argv[2]
                output_dir = sys.argv[3] if len(sys.argv) > 3 else '.'
                if len(sys.argv) > 4:
                    key = read_key_from_file(sys.argv[4], lang=lang) or key
                decoder = YouTubeDecoder(key, lang=lang)
                decoder.decode(video_file, output_dir)
                return
        # unknown arg -> fall through to interactive

    while True:
        print("\n" + "=" * 60)
        print(t(lang, 'title'))
        print("=" * 60)
        print(f"\n{t(lang, 'menu_prompt')}")
        print(t(lang, 'menu_0'))
        print(t(lang, 'menu_1'))
        print(t(lang, 'menu_2'))
        print(t(lang, 'menu_3'))

        choice = input(t(lang, 'enter_choice')).strip()

        if choice == '0':
            print_instruction(lang)
            input(t(lang, 'press_enter'))
            continue

        elif choice == '1':
            key = load_key_interactive(lang)
            input_file, output_file = resolve_encode_paths(lang)
            if not input_file or not output_file:
                continue
            encoder = YouTubeEncoder(key, lang=lang)
            encoder.encode(input_file, output_file)
            continue

        elif choice == '2':
            key = load_key_interactive(lang)
            video_file, output_dir = resolve_decode_paths(lang)
            if not video_file or not output_dir:
                continue
            decoder = YouTubeDecoder(key, lang=lang)
            decoder.decode(video_file, output_dir)
            continue

        elif choice == '3':
            print(t(lang, 'goodbye'))
            return

        else:
            print(t(lang, 'unknown_choice', choice=choice))


if __name__ == "__main__":
    main()
