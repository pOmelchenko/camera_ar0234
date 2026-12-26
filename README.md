# AR0234 / DECXIN-3478V1

Документация цветной камеры AR0234 с объективом **200°**: устройство модуля,
распиновка, исходные материалы и запуск на SBC и микроконтроллерах. Основная целевая
плата — **Radxa Dragon Q6A**. На CAM2 проверен цветной захват 1920×1200
по двум линиям CSI, около 60 кадров/с; доступна демка с шумоподавлением.

## Установка на Radxa Dragon Q6A

Для CAM2/J16 доступны [проверенная ручная установка и захват через libcamera](docs/guides/sbc/radxa_dragon_q6a.md).
Для автоматической установки по SSH или с самой платы и прямого захвата RAW10
подготовлена [процедура проверки на Q6A](docs/development/q6a-installer-capture.md).
Этот маршрут ожидает первого аппаратного прогона.

## Камера

| Параметр | Имеющиеся сведения |
| --- | --- |
| Выбранный вариант | Цветная AR0234, объектив 200° |
| Модуль на изображениях продавца | DECXIN-3478V1; физическую ревизию нужно сверить с маркировкой экземпляра |
| Сенсор | Семейство onsemi AR0234CS, global shutter, 1920 × 1200, пиксель 3 мкм |
| Интерфейс модуля | Заявлены четыре линии MIPI CSI-2, FPC 22 контакта с шагом 0,5 мм |
| Внешний запуск | На J2 обозначены STRB, TRG, GND; электрические уровни и временные требования не установлены |
| Проверка работы | Q6A CAM2: драйвер, overlay, кадры и поток проверены; точная схема переходника не зафиксирована |

![Выбранный объектив 200° на модуле DECXIN-3478V1](docs/vendor/ordered-200-degree-lens.png)

Изображения относятся к материалам продавца. Полный код установленного
сенсора, модель объектива и электрическая схема модуля не определены.
120 кадр/с — заявленная возможность сенсора и модуля; фактические режимы
зависят от числа линий, драйвера и приёмника SBC.

## CAD and KiCad

Use the **DECXIN-3478V1 with the 200° lens** for preliminary enclosure and
carrier layout. The assembly includes the estimated M12 holder and lens,
the 22-contact MIPI connector, mounting hardware and rear components.

| Task | File |
| --- | --- |
| Import the complete camera into a mechanical assembly | [STEP](cad/models/DECXIN-3478V1_assembly.step) |
| Inspect or hide individual parts | [FreeCAD](cad/models/DECXIN-3478V1_assembly.FCStd) |
| Edit the component placement or inspect J1 and J2 | [KiCad project](cad/DECXIN-3478V1.kicad_pro) · [PCB](cad/DECXIN-3478V1.kicad_pcb) · [Interface schematic](cad/DECXIN-3478V1.kicad_sch) |

Open the [complete CAD directory](cad/) with KiCad 10 and its standard
footprint and 3D model libraries. The standalone STEP and FreeCAD assemblies
work independently of KiCad.
These files reconstruct the module from the seller drawing and photographs.
The internal circuit and routing are unknown. Check the [dimensions,
assumptions and carrier footprint](cad/README.md) before using the model.

## Найти нужное

| Задача | Документ |
| --- | --- |
| Характеристики, объектив, поток данных | [Справочник модуля](docs/reference/module.md) |
| Подключение FPC и J2 | [Распиновка](docs/reference/pinout.md) |
| Драйверы и ограничения режимов | [Справочник драйверов](docs/reference/drivers.md) |
| Разобраться в документах onsemi | [Документация сенсора](docs/reference/manufacturer.md) |
| Запустить на Q6A | [Проверенная инструкция](docs/guides/sbc/radxa_dragon_q6a.md), [код и результаты](target/sbc/radxa_dragon_q6a/README.md) |
| Оценить путь Raspberry Pi или Jetson | [Raspberry Pi](target/sbc/raspberry_pi/README.md), [NVIDIA Jetson](target/sbc/nvidia_jetson/README.md) |
| Найти все SBC и микроконтроллеры | [Целевые платформы](target/README.md) |
| Проверить исходные документы | [Оригиналы и происхождение](docs/vendor/README.md) |

[Каталог документации](docs/README.md) показывает статус каждого маршрута.
Для Q6A есть инструкция, проверенная на физическом экземпляре; другие платформы
остаются кандидатами. Ревизию модуля и схему своего переходника нужно сверить.

## Работа с репозиторием

```sh
git clone git@github.com:pOmelchenko/camera_ar0234.git
cd camera_ar0234
```

```text
cad/            FreeCAD, STEP and KiCad layout reference
docs/
  reference/    характеристики, распиновка, драйверы
  vendor/       оригинальные файлы, происхождение и SHA-256
  development/  состояние разработки и критерии проверки
target/
  sbc/<board>/  подключение, код, патчи и результаты для SBC
  mcu/<board>/  подключение, код, патчи и результаты для микроконтроллера
```

После аппаратной проверки маршрут оформляется в `docs/guides/<kind>/<board>.md`
с точной конфигурацией, командами и проверяемым результатом. Настройка ОС
и общие интерфейсы SBC описываются в репозитории платы; соединение и драйвер
этой камеры — здесь. Скрипты и патчи добавляются вместе с реальной работой
под соответствующим SBC. Локальные сборки и зависимости исключены из Git.

Из `docs/vendor` целостность оригиналов проверяется на macOS командой
`shasum -a 256 -c SHA256SUMS`, на Linux — `sha256sum -c SHA256SUMS`.
