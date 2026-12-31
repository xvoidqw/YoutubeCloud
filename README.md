# YouTube File Storage / File-to-Video

> Original idea / credit: https://github.com/KorocheVolgin/YouTube-Cloude

A small experimental project that encodes any file into an MP4 video and decodes it back.
Includes a web version (GitHub Pages) and a Python terminal version.

- Web: `web_v9/index.html` (main), `web_v9/index2.html` (special/alternate copy)
- Python: `Converter.py`

---

## 🇬🇧 English
**What it is**
- A local tool that converts any file into a video (`.mp4`) and restores the original file back.

**Features**
- Encode any file to MP4 and decode back.
- Manual file selection (no automatic folder scanning) + drag & drop.
- Shows selected file name and size.
- Optional password/key encryption (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Legacy XOR-encrypted files can still be decoded.
- Key tools: generate / copy / save key / show-hide key.
- Early decode check: if the video is encrypted and no key is entered, decoding stops with a clear message.
- After encoding shows summary (frames, duration, input size, MP4 size).
- Progress bar with overall % and stage %.
- Reset button (clear form/file without page reload).
- Multilingual UI (15 languages), language is remembered.
- Dark-only UI, works locally and on GitHub Pages.

**How to use (Web)**
1. Open `web_v9/index.html` (or the GitHub Pages site).
2. Choose a file, optionally enter/generate a key.
3. Click Encode and then save the MP4.
4. To restore: choose the MP4, enter the same key (if used), click Decode and save the file.

**How to use (Python)**
1. Run `python Converter.py`.
2. Choose Encode/Decode and follow prompts.

---

## 🇺🇦 Українська
**Що це**
- Локальний інструмент, який перетворює будь-який файл у відео (`.mp4`) і відновлює файл назад.

**Можливості**
- Кодування будь-якого файлу в MP4 і декодування назад.
- Ручний вибір файлу (без автосканування папок) + drag & drop.
- Показ імені та розміру вибраного файлу.
- Необов’язкове шифрування ключем/паролем (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Старі XOR-файли також декодуються.
- Інструменти ключа: згенерувати / копіювати / зберегти / показати-сховати.
- Рання перевірка: якщо відео зашифроване, а ключ не введено — декодування зупиняється з зрозумілим повідомленням.
- Після кодування показується підсумок (кадри, тривалість, розмір файлу, розмір MP4).
- Прогрес із загальним % і % етапу.
- Кнопка «Скинути» (очистити форму/файл без перезавантаження).
- Багатомовний інтерфейс (15 мов), мова запам’ятовується.
- Темна тема, працює локально та на GitHub Pages.

**Як користуватись (Web)**
1. Відкрий `web_v9/index.html` (або сайт GitHub Pages).
2. Обери файл, за бажанням введи/згенеруй ключ.
3. Натисни «Закодувати» і збережи MP4.
4. Для відновлення: обери MP4, введи той самий ключ (якщо був), натисни «Декодувати» і збережи файл.

**Як користуватись (Python)**
1. Запусти `python Converter.py`.
2. Обери Encode/Decode і дотримуйся підказок.

---

## 🇷🇺 Русский
**Что это**
- Локальный инструмент, который превращает любой файл в видео (`.mp4`) и восстанавливает его обратно.

**Возможности**
- Кодирование любого файла в MP4 и декодирование обратно.
- Ручной выбор файла (без автосканирования папок) + drag & drop.
- Показ имени и размера выбранного файла.
- Необязательное шифрование ключом/паролем (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Старые XOR-файлы тоже декодируются.
- Инструменты ключа: сгенерировать / копировать / сохранить / показать-скрыть.
- Ранняя проверка: если видео зашифровано, а ключ не введён — декодирование останавливается с понятным сообщением.
- После кодирования показывается итог (кадры, длительность, размер файла, размер MP4).
- Прогресс с общим % и % этапа.
- Кнопка «Сбросить» (очистить форму/файл без перезагрузки).
- Многоязычный интерфейс (15 языков), язык запоминается.
- Тёмная тема, работает локально и на GitHub Pages.

**Как использовать (Web)**
1. Открой `web_v9/index.html` (или сайт GitHub Pages).
2. Выбери файл, при необходимости введи/сгенерируй ключ.
3. Нажми «Закодировать» и сохрани MP4.
4. Для восстановления: выбери MP4, введи тот же ключ (если был), нажми «Декодировать» и сохрани файл.

**Как использовать (Python)**
1. Запусти `python Converter.py`.
2. Выбери Encode/Decode и следуй подсказкам.

---

## 🇪🇸 Español
**Qué es**
- Una herramienta local que convierte cualquier archivo en un video (`.mp4`) y lo restaura de vuelta.

**Funciones**
- Codifica cualquier archivo a MP4 y lo decodifica.
- Selección manual de archivos (sin escaneo automático) + arrastrar y soltar.
- Muestra nombre y tamaño del archivo seleccionado.
- Cifrado opcional por clave/contraseña (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Los archivos antiguos con XOR también se pueden decodificar.
- Herramientas de clave: generar / copiar / guardar / mostrar-ocultar.
- Comprobación temprana: si el video está cifrado y no se ingresa clave, se detiene con un mensaje claro.
- Después de codificar muestra resumen (cuadros, duración, tamaño de entrada, tamaño MP4).
- Barra de progreso con % total y % de etapa.
- Botón Restablecer (limpia formulario/archivo sin recargar).
- Interfaz en 15 idiomas, recuerda el idioma.
- Tema oscuro, funciona localmente y en GitHub Pages.

**Uso (Web)**
1. Abre `web_v9/index.html` (o el sitio de GitHub Pages).
2. Elige un archivo y, opcionalmente, una clave.
3. Pulsa Codificar y guarda el MP4.
4. Para restaurar: elige el MP4, introduce la misma clave y pulsa Decodificar.

---

## 🇫🇷 Français
**Description**
- Un outil local qui convertit n’importe quel fichier en vidéo (`.mp4`) puis le restaure.

**Fonctions**
- Encoder un fichier en MP4 et le décoder.
- Sélection manuelle du fichier (sans scan automatique) + glisser-déposer.
- Affiche le nom et la taille du fichier sélectionné.
- Chiffrement optionnel par clé/mot de passe (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Les anciens fichiers XOR restent décodables.
- Outils de clé : générer / copier / enregistrer / afficher-masquer.
- Vérification anticipée : si la vidéo est chiffrée sans clé, le décodage s’arrête avec un message clair.
- Après encodage : résumé (images, durée, taille d’entrée, taille MP4).
- Barre de progression avec % global et % d’étape.
- Bouton Réinitialiser (sans rechargement de page).
- Interface en 15 langues, langue mémorisée.
- Thème sombre, fonctionne en local et sur GitHub Pages.

**Utilisation (Web)**
1. Ouvrez `web_v9/index.html` (ou le site GitHub Pages).
2. Choisissez un fichier et éventuellement une clé.
3. Cliquez sur Encoder puis enregistrez le MP4.
4. Pour restaurer : choisissez le MP4, saisissez la même clé, puis Décoder.

---

## 🇩🇪 Deutsch
**Was ist das**
- Ein lokales Tool, das beliebige Dateien in ein Video (`.mp4`) umwandelt und wiederherstellt.

**Funktionen**
- Datei zu MP4 kodieren und zurück dekodieren.
- Manuelle Dateiauswahl (kein automatisches Scannen) + Drag & Drop.
- Zeigt Name und Größe der ausgewählten Datei.
- Optionale Verschlüsselung mit Schlüssel/Passwort (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Alte XOR-Dateien bleiben dekodierbar.
- Schlüssel-Tools: generieren / kopieren / speichern / anzeigen-ausblenden.
- Frühe Prüfung: wenn das Video verschlüsselt ist und kein Schlüssel eingegeben wurde, stoppt der Vorgang mit klarer Meldung.
- Nach dem Kodieren: Zusammenfassung (Frames, Dauer, Eingabegröße, MP4-Größe).
- Fortschritt mit Gesamt-% und Stufen-%.
- Reset-Taste (ohne Neuladen).
- Oberfläche in 15 Sprachen, Sprache wird gespeichert.
- Dunkles Design, funktioniert lokal und auf GitHub Pages.

**Nutzung (Web)**
1. Öffne `web_v9/index.html` (oder die GitHub-Pages-Seite).
2. Datei wählen, optional Schlüssel eingeben/generieren.
3. Kodieren und MP4 speichern.
4. Zum Wiederherstellen: MP4 wählen, gleichen Schlüssel eingeben, Dekodieren.

---

## 🇵🇹 Português
**O que é**
- Uma ferramenta local que converte qualquer arquivo em vídeo (`.mp4`) e restaura de volta.

**Recursos**
- Codifica qualquer arquivo para MP4 e decodifica.
- Seleção manual de arquivo (sem varredura automática) + arrastar e soltar.
- Mostra nome e tamanho do arquivo selecionado.
- Criptografia opcional por chave/senha (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Arquivos antigos XOR também podem ser decodificados.
- Ferramentas de chave: gerar / copiar / salvar / mostrar-ocultar.
- Verificação antecipada: se o vídeo estiver criptografado e nenhuma chave for informada, a decodificação para com mensagem clara.
- Após codificar mostra resumo (quadros, duração, tamanho de entrada, tamanho do MP4).
- Progresso com % total e % da etapa.
- Botão Redefinir (limpa sem recarregar a página).
- Interface em 15 idiomas, idioma lembrado.
- Tema escuro, funciona localmente e no GitHub Pages.

**Uso (Web)**
1. Abra `web_v9/index.html` (ou o site do GitHub Pages).
2. Escolha um arquivo e opcionalmente uma chave.
3. Clique em Codificar e salve o MP4.
4. Para restaurar: escolha o MP4, informe a mesma chave e clique em Decodificar.

---

## 🇵🇱 Polski
**Co to jest**
- Lokalne narzędzie, które zamienia dowolny plik w wideo (`.mp4`) i przywraca go z powrotem.

**Funkcje**
- Kodowanie dowolnego pliku do MP4 i dekodowanie.
- Ręczny wybór pliku (bez automatycznego skanowania) + przeciągnij i upuść.
- Pokazuje nazwę i rozmiar wybranego pliku.
- Opcjonalne szyfrowanie kluczem/hasłem (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Stare pliki XOR również da się zdekodować.
- Narzędzia klucza: generuj / kopiuj / zapisz / pokaż-ukryj.
- Wczesne sprawdzenie: jeśli wideo jest zaszyfrowane, a klucz nie został podany, dekodowanie zatrzymuje się z jasnym komunikatem.
- Po kodowaniu pokazuje podsumowanie (klatki, czas, rozmiar wejściowy, rozmiar MP4).
- Pasek postępu z % całości i % etapu.
- Przycisk Reset (bez przeładowania strony).
- Interfejs w 15 językach, zapamiętuje język.
- Ciemny motyw, działa lokalnie i na GitHub Pages.

**Użycie (Web)**
1. Otwórz `web_v9/index.html` (lub stronę GitHub Pages).
2. Wybierz plik i opcjonalnie klucz.
3. Kliknij Koduj i zapisz MP4.
4. Aby przywrócić: wybierz MP4, podaj ten sam klucz i kliknij Dekoduj.

---

## 🇹🇷 Türkçe
**Nedir**
- Herhangi bir dosyayı videoya (`.mp4`) dönüştüren ve geri geri yükleyen yerel bir araç.

**Özellikler**
- Her dosyayı MP4'e kodlar ve geri çözer.
- Manuel dosya seçimi (otomatik tarama yok) + sürükle bırak.
- Seçilen dosyanın adını ve boyutunu gösterir.
- İsteğe bağlı anahtar/parola şifreleme (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). Eski XOR dosyaları da çözülebilir.
- Anahtar araçları: oluştur / kopyala / kaydet / göster-gizle.
- Erken kontrol: video şifreliyse ve anahtar girilmediyse işlem net bir mesajla durur.
- Kodlamadan sonra özet gösterir (kare, süre, giriş boyutu, MP4 boyutu).
- Genel % ve aşama % ilerleme çubuğu.
- Sıfırla düğmesi (sayfa yenilemeden).
- 15 dilli arayüz, dil hatırlanır.
- Koyu tema, yerelde ve GitHub Pages'te çalışır.

**Kullanım (Web)**
1. `web_v9/index.html` dosyasını (veya GitHub Pages sitesini) açın.
2. Dosya seçin, isteğe bağlı anahtar girin/oluşturun.
3. Kodla'ya basın ve MP4'ü kaydedin.
4. Geri almak için MP4'ü seçin, aynı anahtarı girin ve Çöz'e basın.

---

## 🇮🇹 Italiano
**Cos'è**
- Uno strumento locale che converte qualsiasi file in un video (`.mp4`) e lo ripristina.

**Funzioni**
- Codifica qualsiasi file in MP4 e lo decodifica.
- Selezione manuale del file (nessuna scansione automatica) + drag & drop.
- Mostra nome e dimensione del file selezionato.
- Crittografia opzionale con chiave/password (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). I vecchi file XOR sono ancora decodificabili.
- Strumenti chiave: genera / copia / salva / mostra-nascondi.
- Controllo anticipato: se il video è crittografato e manca la chiave, la decodifica si ferma con un messaggio chiaro.
- Dopo la codifica mostra un riepilogo (frame, durata, dimensione input, dimensione MP4).
- Barra di avanzamento con % totale e % fase.
- Pulsante Reimposta (senza ricaricare la pagina).
- Interfaccia in 15 lingue, lingua memorizzata.
- Tema scuro, funziona in locale e su GitHub Pages.

**Uso (Web)**
1. Apri `web_v9/index.html` (o il sito GitHub Pages).
2. Scegli un file e opzionalmente una chiave.
3. Clicca Codifica e salva l'MP4.
4. Per ripristinare: scegli l'MP4, inserisci la stessa chiave e clicca Decodifica.

---

## 🇨🇳 中文
**这是什么**
- 一个本地工具，可将任意文件转换为视频（`.mp4`），并可还原回原始文件。

**功能**
- 将任意文件编码为 MP4，并解码还原。
- 手动选择文件（不自动扫描文件夹）+ 拖放。
- 显示所选文件的名称和大小。
- 可选密钥/密码加密（PBKDF2-HMAC-SHA256 + HMAC-SHA256，encrypt-then-MAC）。旧的 XOR 加密文件仍可解码。
- 密钥工具：生成 / 复制 / 保存 / 显示-隐藏。
- 提前检查：如果视频已加密但未输入密钥，会立即停止并提示。
- 编码完成后显示摘要（帧数、时长、输入大小、MP4 大小）。
- 进度条显示总进度和当前阶段进度。
- 重置按钮（无需刷新页面）。
- 15 种语言界面，并记住语言。
- 深色主题，可在本地和 GitHub Pages 使用。

**使用方法（Web）**
1. 打开 `web_v9/index.html`（或 GitHub Pages 页面）。
2. 选择文件，可选输入/生成密钥。
3. 点击编码并保存 MP4。
4. 还原时选择 MP4，输入相同密钥并点击解码。

---

## 🇯🇵 日本語
**これは何ですか**
- 任意のファイルを動画（`.mp4`）に変換し、元のファイルに復元できるローカルツールです。

**機能**
- 任意のファイルを MP4 にエンコード／デコード。
- 手動ファイル選択（自動スキャンなし）+ ドラッグ＆ドロップ。
- 選択したファイル名とサイズを表示。
- 任意のキー/パスワード暗号化（PBKDF2-HMAC-SHA256 + HMAC-SHA256、encrypt-then-MAC）。旧 XOR 方式のファイルも復号可能。
- キーツール：生成 / コピー / 保存 / 表示・非表示。
- 早期チェック：暗号化されているのにキー未入力の場合、分かりやすいメッセージで停止。
- エンコード後に概要を表示（フレーム数、時間、入力サイズ、MP4 サイズ）。
- 全体%と段階%の進捗バー。
- リセットボタン（ページ再読み込み不要）。
- 15言語対応、言語を記憶。
- ダークテーマのみ、ローカルと GitHub Pages で動作。

**使い方（Web）**
1. `web_v9/index.html`（または GitHub Pages）を開く。
2. ファイルを選び、必要ならキーを入力/生成。
3. エンコードして MP4 を保存。
4. 復元時は MP4 を選び、同じキーを入力してデコード。

---

## 🇰🇷 한국어
**무엇인가요**
- 어떤 파일이든 동영상(`.mp4`)으로 변환하고 다시 원본 파일로 복원하는 로컬 도구입니다.

**기능**
- 임의 파일을 MP4로 인코딩/디코딩.
- 수동 파일 선택(자동 폴더 스캔 없음) + 드래그 앤 드롭.
- 선택한 파일 이름과 크기 표시.
- 선택적 키/비밀번호 암호화(PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC). 기존 XOR 암호화 파일도 복호화 가능.
- 키 도구: 생성 / 복사 / 저장 / 표시-숨기기.
- 조기 확인: 암호화된 영상인데 키가 없으면 명확한 메시지와 함께 중지.
- 인코딩 후 요약 표시(프레임, 길이, 입력 크기, MP4 크기).
- 전체 % 및 단계 % 진행률 표시.
- 초기화 버튼(페이지 새로고침 없이).
- 15개 언어 UI, 언어 기억.
- 다크 테마 전용, 로컬 및 GitHub Pages에서 동작.

**사용법 (Web)**
1. `web_v9/index.html`(또는 GitHub Pages 사이트)을 엽니다.
2. 파일을 선택하고 필요하면 키를 입력/생성합니다.
3. 인코딩 후 MP4를 저장합니다.
4. 복원 시 MP4를 선택하고 같은 키를 입력한 뒤 디코딩합니다.

---

## 🇸🇦 العربية
**ما هذا**
- أداة محلية تحوّل أي ملف إلى فيديو (`.mp4`) ثم تستعيده مرة أخرى.

**الميزات**
- ترميز أي ملف إلى MP4 وفك ترميزه.
- اختيار الملف يدويًا (بدون مسح تلقائي للمجلدات) + سحب وإفلات.
- عرض اسم الملف المحدد وحجمه.
- تشفير اختياري بمفتاح/كلمة مرور (PBKDF2-HMAC-SHA256 + HMAC-SHA256، encrypt-then-MAC). الملفات القديمة المشفرة بـ XOR ما زالت قابلة للفك.
- أدوات المفتاح: إنشاء / نسخ / حفظ / إظهار-إخفاء.
- فحص مبكر: إذا كان الفيديو مشفرًا ولم يتم إدخال المفتاح، يتوقف الفك مع رسالة واضحة.
- بعد الترميز يظهر ملخص (الإطارات، المدة، حجم الإدخال، حجم MP4).
- شريط تقدم بالنسبة الكلية ونسبة المرحلة.
- زر إعادة تعيين (بدون تحديث الصفحة).
- واجهة بـ 15 لغة مع تذكر اللغة.
- سمة داكنة فقط، تعمل محليًا وعلى GitHub Pages.

**الاستخدام (Web)**
1. افتح `web_v9/index.html` (أو موقع GitHub Pages).
2. اختر ملفًا وأدخل/أنشئ مفتاحًا عند الحاجة.
3. اضغط ترميز ثم احفظ MP4.
4. للاستعادة: اختر MP4، أدخل نفس المفتاح، ثم اضغط فك الترميز.

---

## 🇮🇳 हिन्दी
**यह क्या है**
- एक लोकल टूल जो किसी भी फ़ाइल को वीडियो (`.mp4`) में बदलता है और वापस मूल फ़ाइल में रीस्टोर करता है।

**फ़ीचर्स**
- किसी भी फ़ाइल को MP4 में एन्कोड और वापस डिकोड करें।
- मैन्युअल फ़ाइल चयन (ऑटो स्कैन नहीं) + ड्रैग एंड ड्रॉप।
- चुनी गई फ़ाइल का नाम और आकार दिखाता है।
- वैकल्पिक कुंजी/पासवर्ड एन्क्रिप्शन (PBKDF2-HMAC-SHA256 + HMAC-SHA256, encrypt-then-MAC)। पुराने XOR एन्क्रिप्टेड फ़ाइलें भी डिकोड हो सकती हैं।
- कुंजी टूल: जनरेट / कॉपी / सेव / दिखाएँ-छिपाएँ।
- शुरुआती जाँच: यदि वीडियो एन्क्रिप्टेड है और कुंजी नहीं दी गई, तो डिकोडिंग साफ़ संदेश के साथ रुक जाती है।
- एन्कोडिंग के बाद सारांश दिखता है (फ्रेम, अवधि, इनपुट आकार, MP4 आकार)।
- कुल % और चरण % के साथ प्रोग्रेस बार।
- रीसेट बटन (पेज रीलोड बिना)।
- 15 भाषाओं का UI, भाषा याद रहती है।
- केवल डार्क थीम, लोकल और GitHub Pages पर काम करता है।

**उपयोग (Web)**
1. `web_v9/index.html` (या GitHub Pages साइट) खोलें।
2. फ़ाइल चुनें, चाहें तो कुंजी डालें/जनरेट करें।
3. Encode दबाएँ और MP4 सेव करें।
4. वापस पाने के लिए MP4 चुनें, वही कुंजी डालें और Decode करें।

---

## Notes
- Format compatibility (web + Python): 1920x1080, 6 FPS, 80x80 corner markers, 24x16 blocks, spacing 4, 16-color palette with BGR↔RGB swap in web, header `FILE:{name}:SIZE:{bytes}|`, EOF marker, 5 blue shield frames.
- New web-encoded files include a small encryption flag marker in the frame corner for early key checks.
- For GitHub Pages, serve the `web_v9` folder (or copy its contents to the Pages root).

## License
See repository license / original project.

