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

For enclosure layout, download the [complete camera STEP](cad/step/DECXIN-3478V1_assembly.step).
For editing, keep the [CAD directory](cad/) together. KiCad owns the board
and electronics. FreeCAD combines their STEP export with the mechanical parts.
The [board](cad/step/pcb.step) and complete STEP show the dark solder mask
and white silkscreen on both sides. Enable surfaces and face colours in
your STEP viewer to see both layers.

| Component | Editable source | STEP |
| --- | --- | --- |
| PCB, sensor and electronics | [KiCad project](cad/kicad/DECXIN-3478V1.kicad_pro) · [PCB](cad/kicad/DECXIN-3478V1.kicad_pcb) · [External contacts](cad/kicad/DECXIN-3478V1.kicad_sch) | [Board](cad/step/pcb.step) |
| M12 holder | [FreeCAD](cad/freecad/M12_holder.FCStd) | [Holder](cad/step/M12_holder.step) |
| 200° lens | [FreeCAD](cad/freecad/Fisheye_200deg.FCStd) | [Lens](cad/step/Fisheye_200deg.step) |
| Screw and washer | [FreeCAD](cad/freecad/Holder_screw.FCStd) | [Fastener](cad/step/Holder_screw.step) |
| Complete camera | [FreeCAD assembly](cad/freecad/DECXIN-3478V1_assembly.FCStd) | [Assembly](cad/step/DECXIN-3478V1_assembly.step) |

These are estimates from seller material. The internal circuit and routing
are unknown. See the [refresh instructions and model limits](cad/README.md)
before changing the board or relying on clearances.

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
