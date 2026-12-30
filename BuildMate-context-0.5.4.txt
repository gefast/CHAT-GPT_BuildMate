# BuildMate — полный контекст для продолжения разработки

Дата: 30 декабря 2026 года
Текущая версия: 0.5.4
Автор мода: gefast
Язык общения: русский
Minecraft: 26.4.1 · Fabric · Java 25+

ВАЖНО: этот документ предназначен для передачи проекта в другой чат без потери истории. Прочитать полностью перед изменениями. Не начинать проект заново, не просить пользователя повторять требования, не трогать main без прямого указания. Пользователь не программист: давать понятные инструкции на русском. Не выдавать компиляцию за проверку в Minecraft.

---

## 1. Репозиторий и ветки

Репозиторий: https://github.com/gefast/CHAT-GPT_BuildMate

- main не менялась.
- Последняя исходная версия пользователя: BuildMate 0.5.2.
- 0.5.3: ветка buildmate-0.5.3, PR №5: https://github.com/gefast/CHAT-GPT_BuildMate/pull/5.
- 0.5.4: ветка buildmate-0.5.4-catalog-quality-audio.
- PR №6 должен быть draft из buildmate-0.5.4-catalog-quality-audio в buildmate-0.5.3. Не сливать PR и не менять main.
- CI workflow: .github/workflows/build-0.5.4.yml.
- Ветка содержит проверяемый transition patch: patches/BuildMate-0.5.4.patch.gz.b64.
- SHA-256 gzip-патча: 32668aedcd3893da6b46f0efa81ba12b1afed3030e5d59211c6ad282892dd87f.
- SHA-256 исходного ZIP BuildMate-source-0.5.4.zip: f61bc1034ef3a720270b0799788f556db2f6c79353ea5c0aac1e1d1c08bde519.
- ZIP содержит 54 записи, 37 Java-файлов и 3 JSON-файла. zipfile.testzip() прошёл.
- 0.5.4 patch был применён к чистым исходникам 0.5.3 с уже применённой плавной прокруткой. После патча дерево файлов совпало с рабочим деревом 0.5.4 (diff -qr не обнаружил различий).
- Перед новыми коммитами сверить актуальный head SHA ветки и Actions run, не полагаться на предыдущие предположения.

Исторические контексты 0.3–0.4.4:
- BuildMate_ПОЛНЫЙ_КОНТЕКСТ_ДЛЯ_НОВОГО_ЧАТА (1).txt
- BuildMate_ПОЛНЫЙ_КОНТЕКСТ_ДЛЯ_НОВОГО_ЧАТА (2).md
Они находятся в main. Это исторические записи; для 0.5.4 этот файл имеет приоритет.

## 2. Требования пользователя к 0.5.4

Пользователь не хочет публичный релиз и делает мод для себя. Основные претензии к 0.5.3:
- Файл контекста не был предоставлен отдельной загрузкой.
- В каталоге слишком мало схем.
- Обложек почти нет, а карточки отображались и без изображения.
- Старое 3D-превью было непонятным и малоинформативным, напоминало разрозненные иконки предметов.
- Звук нажатия звучал странно.
- Звук должен быть выключен по умолчанию, иметь регулируемую громкость и отдельный экран настроек с каталогом вариантов.
- BETA относится только к каталогу; само название мода должно оставаться BuildMate.

Требования:
1. В каталоге не должно быть карточек, пока нет работающего декодированного изображения ИЛИ полноценного 3D-превью схемы.
2. Обложки должны действительно декодироваться. MCS Blueprints использует WebP, обычный NativeImage Minecraft не декодирует WebP.
3. Если обложки нет или она недекодируема, скачать схему в staging, распарсить, сформировать миниатюру по фактической геометрии и текстурам блоков, зарегистрировать все кадры и только после этого добавлять карточку.
4. 3D-превью должно напоминать маленькую голограмму, а не ряд предметных иконок. При наведении плавно крутится.
5. Количество доступных схем должно быть больше: объединённый поиск из независимых источников и расширенные категории.
6. Звуки интерфейса выключены по умолчанию. Пользователь может включать звук, менять громкость и выбирать звук из понятного каталога на экране «Настройки → Звуки».
7. В звуковом экране нужны прослушивание выбранного звука, предпросмотр успеха и ошибки.
8. Не менять глобальную громкость Minecraft; переключатель влияет только на BuildMate.
9. Надпись BETA показывается только в каталоге. В metadata, главном меню и названии мода её быть не должно.
10. Сохранить старые функции 0.5.3: голограмма, управление размещением, HUD, материалы/слои/шалкеры, профили, сортировка, редакторы.
11. Сохранять оптимизацию для слабого ноутбука: лимиты на запросы, размер картинок/схем, число блоков превью, поток рендера, кэш.
12. Сохранять новый контекст после каждого большого изменения, давать отдельную ссылку/файл для скачивания.

## 3. Техническая платформа

- Minecraft 26.4.1.
- Java 25+.
- Fabric Loader 0.20.1+.
- Fabric API 0.170.1+26.4.1.
- Gradle 9.9.0.
- Loom 1.20-SNAPSHOT.
- Клиентский Fabric-мод.
- Mod Menu — дополнительная интеграция для настроек, не обязательная жёсткая зависимость.
- Автор: gefast; mod id: buildmate.
- Папка схем: <gameDir>/schematics.
- Не использовать удалённые старые GUI API (TextFieldWidget/displayClientMessage) и GLFW API, отсутствующие в новом Minecraft target.

## 4. Источники галереи

Источники внутри 0.5.4:
1. Mosaicary — публичный каталог схем. API: https://mosaicary.com/api/builds
2. MCS Blueprints — каталог средневековых/фэнтезийных построек. API root: https://www.mcschematic.top/api/v1; поиск /blueprints; версии/обложки по /blueprints/{id}/versions/{version}/images/0?size=card.
3. RedenMC — публичный каталог LitematicaShare. Search: https://redenmc.com/api/mc-services/litematica/search?q={query}&limit={limit}&offset={offset}. Fixed share download: https://redenmc.com/api/mc-services/yisibite/{key}/download/{attachmentIndex}.
4. Vanilla structures: https://mc-api.bisai.dev/v1/structures

Для Reden показывать только опубликованные LitematicaShare. LitematicaGen требует пользовательские X/Y/Z размеры и не является одним готовым blueprint; не подменять им постройку в галерее.

Текущая выдача объединяет Mosaicary, MCS и Reden (при недоступности одного источника остальные продолжают работать). Ванильные шаблоны отдельны. Категории расширены: medieval homes, taverns, villages, castles, forts, ruins, ancient temples, fantasy, Asian/East Asian, Nordic, cities, harbors, farms, vehicles, redstone, decorative.

Внешние каталоги вынесены в отдельный экран со ссылками для открытия в браузере:
- Shulkr
- MC-Schematics
- CrabMatica
- MineSchematic
- MinecraftMaps

Они не скрейпятся автоматически. Для некоторых из этих сайтов обнаружены запреты на scraping/crawling/overload/mass downloads; открытие официальной страницы внешним браузером не означает интеграцию их базы в мод. Личное использование не отменяет условия сайта или права автора.

Лицензии:
- Mosaicary отбирает открытые лицензии и сохраняет attribution.
- Для MCS/Reden сохранять и отображать условия автора, как вернул источник; неизвестные условия нельзя переименовывать в CC0.
- Не обещать, что источники всегда доступны или что каталог содержит «весь интернет».

## 5. Форматы и скачивание

Поддерживаемые парсеры:
- .litematic — Litematica.
- .schem — Sponge/WorldEdit.
- .schematic — classic MCEdit Alpha NBT; некоторые старые numeric IDs и tile entities не конвертируются в современные block states без потерь.
- .nbt — только поддерживаемые структурные layouts, определяемые parser.

Не объявлять полноценной поддержку Axiom .bp и Bedrock .mcstructure без отдельного парсера.
- Скачивание — в staging, max 64 MiB.
- Предпросмотр исходного файла ограничен примерно 20 MiB.
- Файл сохраняет исходное/целевое расширение до проверки.
- После скачивания существующий BuildMateSchematicReader должен подтвердить, что файл реально читается.
- Только затем файл переносится в schematics.
- Sidecar содержит source, author, creator/licence terms, source link.
- Частичные или повреждённые файлы в библиотеку не попадают.
- Для Reden используется fixed attachment URL; скачанная схема проходит тот же parser validation.
- Не заявлять, что все .nbt variants автоматически читаются.

## 6. Обложки и строгий фильтр карточек

Главное правило 0.5.4: **каталог не показывает карточку, пока не готов хотя бы один настоящий визуальный способ просмотра.**

Порядок:
1. Сначала попытаться скачать оригинальную обложку в рамках разрешённого host/provider.
2. Ограничить скачивание картинки (~3 MiB), таймаут, размер после decode (max side 4096, max 8MP, normalization width 640).
3. Использовать ImageIO WebP plugin для MCS WebP; декодировать image и normalize to PNG.
4. Отклонить blank/transparent/placeholder images. Визуальная проверка использует выборку 64 точек; нужен видимый пиксельный сигнал/несколько цветов.
5. Если картинка не прошла, скачать реальную схему в catalog-preview-staging (max 20 MiB), распарсить облегчённым BuildMateSchematicReader.readBlueprintForPreview.
6. Сгенерировать 12 кадров текстурированного изометрического 3D-превью.
7. Зарегистрировать все 12 кадров; только при успехе карточка добавляется в entries.
8. Если не вышло ни изображения, ни 3D, candidate скрывается. Никаких placeholder entries или случайных картинок.
9. Кэш ограничен: page cache max 96 / 10 min; preview metadata cache ~12 items; normalized disk cache limit ~48 MiB/~95 images; cleanup old items.

3D preview:
- Новый BuildMateGalleryPreviewRenderer.java.
- 12 frames, 288×96 pixels each.
- Pre-render once, then hover selects frame every 55 ms (~18 FPS).
- Geometry uses baked Minecraft block models via BuildMateBlockModels, with actual Minecraft texture atlas pixel samples.
- Each face uses 8×8 sample from TextureAtlasSprite.getPixelARGB(0,x,y); actual texture pattern mapped onto two projected triangles.
- Directional shading, occlusion of internal cube faces, alpha/hologram glow, soft ring/bounds, dimension information.
- Keeps model proportions (fit centered rather than stretching into full card width).
- Budget max 3,500 blocks per schematic, parser pre-samples up to ~9,000.
- Single ThreadPoolExecutor for model raster; queue max 6. If rejected, preview returns failure rather than filling memory.
- Only real successful image/frame preview entries become visible.
- Это 2D rasterized 12-angle miniature, not a fully interactive 3D Minecraft viewport. It uses actual baked model geometry and texture atlas, but block entities/state/tile data are not complete. Не называть его полноценной 3D игрой/полным рендером Litematica.
- Нужен in-game feedback пользователя, чтобы настроить размер, контраст, угол и разборчивость. CI не подтверждает качество изображения на конкретной видеокарте.

## 7. Звуковой центр

- Отдельный BuildMateSoundsScreen.java, кнопка «Звуки» из BuildMateSettingsScreen.
- Master enabled default false.
- Volume default 35%.
- Preset default soft.
- Config version migration: старый config без новой настройки должен записать disabled-by-default состояние.
- Presets: soft, glass, pixel, wood, chime.
- Vanilla event IDs use soft button, amethyst/glass, wood and chime-like cues. Sound manager fallback uses Minecraft UI button sound if resolver for selected ID unavailable.
- Dedicated audition: current sound, success, error; preview works while master toggle off. Normal UI actions respect master toggle and chosen volume.
- User adjusts volume +/-5%.
- Does not touch global Minecraft sound categories/settings.
- In-game test: default OFF on fresh config; old settings migrate off; turn on and test click/success/error; select presets and audition; adjust volume; restart and verify persistence.
- Avoid loud/repetitive cues.

## 8. BETA label / title

- fabric.mod.json name stays BuildMate.
- Main screen stays BuildMate.
- Only BETA tag belongs to catalog screen header.
- Workflow checks no mod metadata named "BuildMate 0.5.4 BETA".
- Future release metadata/version naming shouldn't make user think the entire mod is beta.

## 9. Сохранённые функции 0.5.3 и older versions

Preserve:
- Hologram renderer, full/partial modes, bounds, distance control.
- Placement settings, quick placement one click vs continuous chain, aim target.
- HUD and HUD editor.
- Materials, portable shulker scan, shulker packing.
- Materials by first N layers, from bottom local Y=0, step 1 and 10; selected layer count, inventory/shulker available stock and missing stock.
- Inventory sorting/undo guarded by container state.
- Profiles/config import/export.
- Create schematic / selection tool.
- Part Studio and textured preview.
- Multiple themes.
- Screens and Mod Menu hooks.
Do not reset or replace these features during future refactor.

## 10. CI workflow and validation

Workflow .github/workflows/build-0.5.4.yml:
1. Checkout branch buildmate-0.5.4-catalog-quality-audio.
2. Java Temurin 25 and Gradle 9.9.0.
3. Verify/extract 0.4.3 source archive from repo.
4. Reapply checksum-validated patch sequence 0.4.4, 0.4.5, 0.5.1, 0.5.2, 0.5.3.
5. Apply smooth scrolling from tools/apply_smooth_scroll.py.
6. Decode/check SHA gzip 0.5.4 transition patch and apply.
7. Run tools/validate_buildmate.py.
8. Validate metadata/locales and build.
9. Upload BuildMate-source-0.5.4 and BuildMate-0.5.4 artifacts.
- CI command: gradle clean build --no-daemon --no-configuration-cache.
- New branch PR should remain draft.

Local static checks performed on 0.5.4:
- python tools/validate_buildmate.py <root> passed.
- 37 Java files checked for brace/parenthesis/bracket balancing and duplicate imports.
- JSON metadata/ru_ru/en_us parsed.
- Checks verify WebP plugin, 12 frame renderer, texture sampling, preview strict gate, Reden source, sound settings, smooth scroll, BETA-only catalog.
- Patch applied to a clean 0.5.3 source tree with smooth scroll and compared byte-for-byte; diff -qr no output.
- Patch gzip SHA: 32668aedcd3893da6b46f0efa81ba12b1afed3030e5d59211c6ad282892dd87f.
- Source zip SHA: f61bc1034ef3a720270b0799788f556db2f6c79353ea5c0aac1e1d1c08bde519.
- Source zip has 54 entries and passed testzip.
- Full Gradle compile not performed locally: only JDK 21, no Gradle executable; project needs Java 25. GitHub Actions must prove compile.

IMPORTANT: successful CI proves compile/package and static script only. It does NOT prove live API connection, image decoding in-game, 12-frame renderer aesthetic/performance, sound/settings runtime, or stability on all Sodium/GPU configs. Never tell user these were tested directly.

## 11. Required in-game test checklist after JAR delivery

1. Minecraft 26.4.1 + Fabric Loader 0.20.1+ + Fabric API 0.170.1+ + Java25.
2. Main menu and metadata should say BuildMate; BETA only appears at top of catalogue.
3. Open catalog, use medieval house, medieval tavern, castle, ancient temple, fantasy village, nordic, asian temple, harbor; verify Mosaicary, MCS and Reden.
4. No entry may show without cover or complete 12-frame model preview. If an entry is missing, it should be hidden rather than show blank placeholder.
5. Check an MCS WebP cover; it should decode/show actual image.
6. Check a source item with no image: 3D mini hologram should be complete, correctly proportioned, textured, legible, and rotate on hover.
7. Inspect card text with long author/title/license; should not overlap button.
8. Try clicking Download; format and import should work, unsupported source files must be rejected with error and not enter library.
9. Wheel scroll should be smooth and card click positions should track animated card positions.
10. Settings → Sounds: verify default OFF; test all presets; volume changes; success/error samples; toggling off silences BuildMate cues only; restart and verify persistence.
11. Materials → Layers: choose 5, 10, 15 etc; verify first N bottom-up layers, materials, stock, shortages, packing.
12. Re-test old hologram/placement/HUD/profiles/sorting.
13. On weak laptop with Sodium, note FPS/RAM during catalogue scrolling and preview generation. Do not claim low-end optimization confirmed without measurements.

## 12. Установка

1. Exit Minecraft / launcher.
2. Make a backup of current BuildMate JAR.
3. Remove only old BuildMate JAR from the profile's mods folder.
4. Put buildmate-0.5.4.jar there. Do not delete Fabric API, Sodium, Mod Menu or other mods.
5. Start Minecraft 26.4.1 with Java25 and Fabric.
6. If crash, send latest.log/crash report. Do not randomly delete other mods.

## 13. Remaining tasks for next chat

1. Verify newest workflow run on exact head SHA and PR #6.
2. If failed, inspect GitHub job logs and fix the first real compilation/API error.
3. If success, download BuildMate-0.5.4 artifact and BuildMate-source-0.5.4 artifact.
4. Verify ZIP/JAR integrity, embedded fabric.mod.json, version 0.5.4, Minecraft 26.4.1, Java25+, author gefast, class count, jar SHA/size.
5. Update this context file with the exact successful Actions run, artifact IDs, JAR SHA, source SHA and new commit.
6. Keep PR #6 draft; do not merge and do not touch main.
7. Provide user with direct downloadable JAR, source ZIP and this context file.

---

Current state: source and patch are statically checked; branch and workflow are created; CI may still be pending. No claim of successful Java25 build or Minecraft runtime until verified.


## Дополнение от 30 декабря 2026 года, 19:12 UTC — texture cache deduplication

- Дополнительный патч: `patches/BuildMate-0.5.4.1.patch.gz.b64`.
- SHA-256 gzip: `32fd614d8f07a3e6519cfb7faaa958cde9868df54aac859739a683daad8bcb77`.
- Workflow `.github/workflows/build-0.5.4.yml` теперь применяет этот patch после основного 0.5.4 и повторно запускает static validator.
- `TextureKey` в `BuildMateGalleryPreviewRenderer.java` теперь реализует `equals/hashCode` с `Arrays.equals/hashCode` для содержимого sampled texture pixels, tint, shade и direction. До этого record сравнивал массив пикселей по ссылке, мог сохранять одинаковые texture tile samples как разные cache entries и расходовать лишнюю память.
- Уточнён комментарий о frame size 288×96 и комментарий о 16 результатах × 3 providers для 48-card page.
- Локальная проверка incremental patch: применён к дереву после основного 0.5.4 patch, затем проверены `cmp` двух изменённых Java-файлов против текущего working tree; оба совпали.
- `tools/validate_buildmate.py` повторно прошёл после этих изменений.
- Git commit, добавивший incremental patch: `27a4d3f8a6e207d7fad55464c263723b9b992c62`.
- Git commit, обновивший 0.5.4 workflow: `b97be7e9b2998f13c641e2e1771597b0263dcd12`.
- Актуальный PR №6 остаётся draft: https://github.com/gefast/CHAT-GPT_BuildMate/pull/6.
- Актуальный Actions run после включения incremental patch: №52820789397, состояние `queued`: https://github.com/gefast/CHAT-GPT_BuildMate/actions/runs/52820789397.
- Предыдущие runs 52820765478, 52820122476 и 52819873531 тоже стояли в очереди; это очередь runner, не доказательство успеха или ошибки компиляции.
- Не выдавать JAR 0.5.3 или артефакт без incremental patch за итоговый BuildMate 0.5.4.
- Текущий локальный source ZIP нужно пересобрать после incremental edits. SHA исходного ZIP, записанный в разделе 1 выше, относится к предыдущей редакции до последних texture cache изменений; после пересборки заменить hash/size/entry count в этом файле и выдать пользователю новую ссылку.


## Дополнение 30 декабря 2026 года, 19:17 UTC — потокобезопасная регистрация WebP

- Обнаружена гонка: ImageIO.scanForPlugins() вызывался на одном из трёх worker-потоков, но AtomicBoolean выставлялся до завершения сканирования. Другой поток мог вызвать ImageIO.read() до регистрации WebP SPI.
- Исправлено методом ensureImageIOPlugins() с double-checked locking на volatile boolean + synchronized (IMAGE_IO_LOCK). Флаг публикуется только после завершения scanForPlugins. Удалён прежний AtomicBoolean.
- Дополнительный patch: patches/BuildMate-0.5.4.2.patch.gz.b64; SHA-256 gzip ecdecc317a2868a32c93a7042db3e6384c192576d1271ccd83d11dd1c92954e8.
- Workflow применяет patch 0.5.4.2 после 0.5.4.1 и проверяет наличие ensureImageIOPlugins и IMAGE_IO_LOCK.
- Incremental patch проверен на tree после 0.5.4.1; cmp изменённого Java-файла против актуального working tree прошёл.
- Самостоятельный параллельный тест one-time initialization (100 задач, 3 потока) прошёл: scan выполняется ровно один раз, ни один reader не обгоняет инициализацию.
- Статический validator повторно прошёл: 37 Java files, JSON/locales, catalogue gate, Reden, WebP, textured preview, bounded renderer, sound centre, smooth scroll.
- Актуальный локальный source ZIP BuildMate-source-0.5.4.zip: SHA-256 f0a28a3fe17c8666d2a2ccfb0e6f1dc8c7d8fb5b2989329b6e40cab439eeab21, size 171166 bytes, 54 entries, 37 Java, 3 JSON, 2 Python, zip integrity passed.
- CI workflow обновлён, чтобы context-only commits не запускали новую Gradle сборку (paths-ignore для context files).
- Новый workflow commit с incremental patch 0.5.4.2: f01068cd1fa1d9be48427b3cc63a97e6ccc5b025.
- Дополнительный workflow commit с paths-ignore: c412ef4f50c76052fc39936c26fe3e471b6c5ba9.
- Новый Actions run после включения thread-safe WebP init ожидается на head c412ef4f50c76052fc39936c26fe3e471b6c5ba9; проверить его ID/status отдельно. Старые runs 52821665368 и 52821640666 оставались queued.
- PR №6 остаётся draft, main не изменяется. Пока не скачан JAR из успешного run, не утверждать, что Gradle compilation прошла.


## Финальная редакция контекста — 30 декабря 2026 года, 19:18 UTC

Текущий локальный архив исходников после patch 0.5.4.2:
- Файл: BuildMate-source-0.5.4.zip
- SHA-256: f0a28a3fe17c8666d2a2ccfb0e6f1dc8c7d8fb5b2989329b6e40cab439eeab21
- Размер: 171166 байт; 54 записей; 37 Java, 3 JSON, 2 Python; zip integrity passed.
- Этот hash заменяет более ранний hash исходного ZIP, указанный выше до второго incremental patch.

Patch 0.5.4.2 устраняет race condition при первой ImageIO WebP plugin registration: три IO worker threads теперь используют double-checked locking, публикация IMAGE_IO_SCANNED происходит только после окончания scanForPlugins. Проверен отдельным parallel self-test: 100 вызовов / 3 потока / одна инициализация. TextureKey content-equality/hash self-test тоже прошёл.

Последняя статическая проверка tools/validate_buildmate.py прошла все 37 Java-файлов и JSON/locales.

Последний Actions run: #52821805529, статус queued, runner не назначен. URL: https://github.com/gefast/CHAT-GPT_BuildMate/actions/runs/52821805529. Head commit workflow: c412ef4f50c76052fc39936c26fe3e471b6c5ba9. Более ранние runs 52821665368, 52821640666, 52820997043, 52820972127 и остальные тоже queued. Не считать compilation successful.

Workflow теперь игнорирует обновления трёх context files через paths-ignore; последующие изменения только этих документов не должны создавать новый gradle run.

Текущая ветка к моменту этого контекстного коммита: buildmate-0.5.4-catalog-quality-audio. PR #6 остаётся draft, base buildmate-0.5.3, main не меняется.


## Исправление CI после Run #52821805529

- По логу GitHub Actions run 52821805529/job 163509167388 подтверждено: все шаги восстановления исходной версии 0.4.3–0.5.3 прошли, а шаг Apply BuildMate 0.5.4 остановился на проверке SHA-256 основного архива патча. До gzip -t, применения патча и Gradle build дело не дошло.
- Причина: неверная ожидаемая SHA-256, записанная в моём workflow. Сам файл в репозитории прочитан, base64 декодирован, SHA-256 вычислена повторно из содержимого файла.
- Фактическая SHA-256 файла patches/BuildMate-0.5.4.patch.gz.b64 после base64 decode: 32668aedcd3893da6b46f0efa81ba12b1afed3030e5d59211c6ad282892dd87f. Workflow исправлен именно на это значение коммитом 069bce124195259a2084e68a016abd9053e6f7d9.
- Контрольные суммы incremental patch 0.5.4.1 и 0.5.4.2 перепроверены непосредственно из GitHub: обе совпадают с workflow.
- Новый CI run #52828718714: https://github.com/gefast/CHAT-GPT_BuildMate/actions/runs/52828718714; job 163532666574; head commit 069bce124195259a2084e68a016abd9053e6f7d9. Статус при записи контекста: in_progress. Java 25 setup прошёл; Gradle setup выполняется; остальные шаги ожидают. Не утверждать compile success, пока run не завершится.
- PR #6 остаётся draft; main не изменён.


## Важное исправление CI — 30 декабря 2026 года, 20:28 UTC

Предыдущие SHA-суммы основного патча/статусы устарели; актуальное состояние ниже имеет приоритет.

- Run #52821805529 остановился из-за неверной SHA в workflow.
- Run #52828718714 показал, что старый gzip основной patch также был повреждён.
- Поэтому основной 0.5.4 patch пересобран заново из проверенных source ZIP BuildMate 0.5.3-scroll-RC и BuildMate-source-0.5.4.zip. gzip проходит gzip -t, patch накладывается на чистую базу 0.5.3-scroll-RC, а итоговое дерево совпадает с целевой 0.5.4 working tree; diff -qr не обнаружил различий.
- Rebuilt gzip: 35,102 bytes; Base64: 46,804 chars. SHA-256 gzip: 32668aedcd3893da6b46f0efa81ba12b1afed3030e5d59211c6ad282892dd87f. SHA-256 raw patch: ee1f9d46bbdf3ce55299dc105ef3df2cbdbb919db4409d47d97ff233bd361d92.
- Проверена непосредственно GitHub-конкатенация Base64-фрагментов (fetch каждого файла после записи): 46,804 символа -> 35,102 декодированных байта -> SHA совпадает с gzip на диске.
- Workflow применяет только rebuilt main patch. Он уже содержит texture cache equality (0.5.4.1) и thread-safe WebP ImageIO registration (0.5.4.2); повторное применение этих incremental patches удалено из workflow, а проверки присутствия методов/исправлений оставлены.
- Run #52833401756: основной patch SHA/gzip/patch применились, но pipeline затем остановился, потому что workflow повторно пытался применить 0.5.4.1/0.5.4.2, уже встроенные в main patch. Это исправлено удалением повторного apply, не ослаблением checksum/gzip проверок.
- Актуальный workflow commit 8903938fce4ed6e130aa42d6bbd91c6995ba4d38.
- Новый run #52833647402: https://github.com/gefast/CHAT-GPT_BuildMate/actions/runs/52833647402; job 163549414155; head SHA 8903938fce4ed6e130aa42d6bbd91c6995ba4d38. Статус при записи: in_progress; Java 25 setup прошёл, Gradle 9.9.0 setup выполняется, сборочные/patch шаги ещё не начались. Не выдавать JAR до success.
- Source ZIP BuildMate-source-0.5.4.zip: 171,166 bytes; SHA-256 f0a28a3fe17c8666d2a2ccfb0e6f1dc8c7d8fb5b2989329b6e40cab439eeab21; 54 entries, 37 Java, 3 JSON, 2 Python, integrity passed.
- PR #6 оставлен draft, base buildmate-0.5.3; main не изменён.

## ФИНАЛЬНЫЙ РЕЗУЛЬТАТ СБОРКИ 0.5.4 — 30 декабря 2026, 20:43 UTC

### Исправленные ошибки компиляции
Пользователь прислал полный вывод Gradle run #52833647402 с пятью ошибками. Исправлены:
1. BuildMateCatalogRepository.java:737: явная типизация comparator через (Path path) ->.
2–3. BuildMateSoundManager.java: resolve возвращает Holder<SoundEvent>, найденные события оборачиваются через Holder.direct, fallback SoundEvents.UI_BUTTON_CLICK оставлен как holder; аргументы SimpleSoundInstance.forUI передаются как pitch, volume.
4–5. BuildMateBlockModels.java: вместо NeoForge-only TextureAtlasSprite.getPixelARGB читается ресурсная PNG-текстура из активного ResourceManager через NativeImage.read(...).getPixel(...). Учитываются vanilla/mod/resource-pack текстуры; sample cache ограничен 256 элементами. Static validator теперь отсекает возврат NeoForge-only API.
Отдельный incremental patch patches/BuildMate-0.5.4.1-compile-fix.patch.gz.b64 проверяется workflow по SHA/gzip. Его gzip SHA-256: 5566f0a8df40cacb99058d578aefc39fd058404c3d0f55d9c7d47891b8bd60ba. Полная последовательность патчей локально воспроизведена; итоговая структура файлов совпала побайтно.

### Успешный CI
- Workflow commit: d4f112c912cdbb1aa87cce603f2852385811115f.
- Patch commit: 52e323afc806b9fc517fb2b14a933308bcfd620a.
- GitHub Actions run #52836081279, job 163557646099: https://github.com/gefast/CHAT-GPT_BuildMate/actions/runs/52836081279 — success.
- Apply BuildMate 0.5.4.1 Fabric API compile fixes, Validate metadata and resources, Build the mod, Upload the mod JAR завершились success.
- PR #6 остаётся open + draft, base buildmate-0.5.3; merge не выполнялся, main не менялся.

### Артефакты успешного CI run
- JAR artifact ID 18275093458, GitHub artifact ZIP BuildMate-0.5.4, 5,420,394 байта, SHA-256 e5c709d9faeeac5926114798d3f224207ab6ac8112fc92a0f0394d25b6b20dd5; ZIP integrity test passed.
- Извлечённый buildmate-0.5.4.jar: 5,420,242 байта, SHA-256 27667f87e9e442f27c9e8ea81a1ac83dc057c550b2e8bc3057d6a50eda393815; unzip -t passed.
- JAR inventory: 115 entries, 100 class files; присутствуют BuildMateBlockModels, BuildMateSoundManager, BuildMateCatalogRepository, BuildMateGalleryPreviewRenderer, BuildMateSoundsScreen, BuildMateWebCatalogsScreen.
- fabric.mod.json подтверждён: id buildmate, version 0.5.4, author gefast; dependencies Minecraft ~26.4.1, Loader >=0.20.1, Fabric API >=0.170.1, Java >=25.
- В JAR включены webp-imageio-0.11.0.jar и kotlin-stdlib-2.4.0.jar.
- Source artifact ID 18276795752, ZIP BuildMate-source-0.5.4, 595,361 байт, SHA-256 1b23149e9c851c0ff3ee7562913a6858885c44cec25900572f39e352cae17719; ZIP integrity test passed.

### Проверка и ограничения
Gradle/Java 25 компиляция и создание JAR подтверждены GitHub Actions; ZIP/JAR целостность, metadata и наличие классов проверены локально. Полноценный запуск Minecraft и ручной runtime-тест экранов/звуков/превью не проводился. Для установки требуются Minecraft 26.4.1, Fabric Loader 0.20.1+, Fabric API 0.170.1+ и Java 25. Не заявлять, что in-game runtime уже протестирован.
