import { world, system } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";

const ITEM = {
  link: "vmlink:virtualmaster_link",
  computer: "vmlink:computer",
  monitor: "vmlink:monitor",
  monitorWide: "vmlink:monitor_wide",
  monitorRetro: "vmlink:monitor_retro",
  tablet: "vmlink:tablet",
  phone: "vmlink:phone",
  keyboard: "vmlink:keyboard",
  mouse: "vmlink:mouse"
};

const lastMonitorTap = new Map();
const DOUBLE_TAP_TICKS = 9;

function showAndroidDesktop(player) {
  player.setDynamicProperty("vmlink:screen_open", true);
  new ActionFormData()
    .title("VirtualMaster • Android")
    .body("Виртуальный Android — игровой интерфейс Minecraft. Это пока не настоящая Android VM и не запускает APK.")
    .button("Приложения")
    .button("Файлы")
    .button("Настройки")
    .button("Импорт приложения")
    .button("Свернуть экран")
    .show(player)
    .then((r) => {
      if (r.canceled) {
        player.setDynamicProperty("vmlink:screen_open", false);
        return;
      }
      if (r.selection === 0) showApps(player);
      if (r.selection === 1) showFiles(player);
      if (r.selection === 2) showSettings(player);
      if (r.selection === 3) showImportInfo(player);
      if (r.selection === 4) {
        player.setDynamicProperty("vmlink:screen_open", false);
        player.sendMessage("§7Экран Android свёрнут.");
      }
    })
    .catch(() => player.setDynamicProperty("vmlink:screen_open", false));
}

function showApps(player) {
  new ActionFormData()
    .title("Приложения Android")
    .body("Демонстрационные приложения интерфейса:")
    .button("Браузер")
    .button("Галерея")
    .button("Калькулятор")
    .button("Настройки")
    .button("Назад")
    .show(player)
    .then((r) => {
      if (r.canceled || r.selection === 4) return showAndroidDesktop(player);
      const apps = ["Браузер", "Галерея", "Калькулятор", "Настройки"];
      new ActionFormData()
        .title(apps[r.selection])
        .body("Это демонстрация приложения внутри Minecraft. Настоящее Android-приложение откроется только после отдельной интеграции с Virtual Master.")
        .button("На рабочий стол")
        .show(player)
        .then(() => showAndroidDesktop(player))
        .catch(() => {});
    })
    .catch(() => {});
}

function showFiles(player) {
  new ActionFormData()
    .title("Файлы")
    .body("Внутреннее хранилище демонстрации\n• Документы\n• Изображения\n• Загрузки\n\nЭто не файловая система Virtual Master.")
    .button("Назад")
    .show(player)
    .then(() => showAndroidDesktop(player))
    .catch(() => {});
}

function showSettings(player) {
  new ActionFormData()
    .title("Настройки Android")
    .body("Устройство: VirtualMaster Monitor\nСистема: Android (демо)\nСостояние экрана: включён")
    .button("Назад")
    .show(player)
    .then(() => showAndroidDesktop(player))
    .catch(() => {});
}

function showImportInfo(player) {
  new ActionFormData()
    .title("Импорт приложений")
    .body("Minecraft-аддон пока не может передать APK в Virtual Master. Для настоящего импорта APK нужно использовать встроенную функцию импорта самого Virtual Master. Прямое управление появится только при наличии поддерживаемого API или отдельного Android-компаньона.")
    .button("Понятно")
    .show(player)
    .then(() => showAndroidDesktop(player))
    .catch(() => {});
}

function showComputer(player) {
  new ActionFormData()
    .title("VirtualMaster PC")
    .body("Компьютер с виртуальным Android.\nВыбери действие:")
    .button("Включить Android")
    .button("Информация об устройствах")
    .button("Выключить")
    .show(player)
    .then((r) => {
      if (r.canceled) return;
      if (r.selection === 0) showAndroidDesktop(player);
      if (r.selection === 1) showDevices(player);
      if (r.selection === 2) {
        player.setDynamicProperty("vmlink:screen_open", false);
        player.sendMessage("§7Компьютер выключен.");
      }
    })
    .catch(() => {});
}

function showDevices(player) {
  new ActionFormData()
    .title("Устройства VirtualMaster")
    .body("Компьютер, мониторы, планшет, телефон, клавиатура и мышь. В этой версии они пока работают как игровые предметы.")
    .button("Назад")
    .show(player)
    .then(() => showComputer(player))
    .catch(() => {});
}

function useMonitor(player) {
  const id = player.id;
  const tick = system.currentTick;
  const previous = lastMonitorTap.get(id);

  if (previous !== undefined && tick - previous <= DOUBLE_TAP_TICKS) {
    lastMonitorTap.delete(id);
    player.setDynamicProperty("vmlink:screen_open", false);
    player.sendMessage("§7Экран монитора свёрнут.");
    return;
  }

  lastMonitorTap.set(id, tick);
  system.runTimeout(() => {
    if (lastMonitorTap.get(id) !== tick) return;
    lastMonitorTap.delete(id);
    showAndroidDesktop(player);
  }, DOUBLE_TAP_TICKS);
}

function useDevice(player, typeId) {
  if (typeId === ITEM.link || typeId === ITEM.computer) return showComputer(player);
  if (typeId === ITEM.monitor || typeId === ITEM.monitorWide || typeId === ITEM.monitorRetro) return useMonitor(player);
  if (typeId === ITEM.tablet || typeId === ITEM.phone) return showAndroidDesktop(player);
  if (typeId === ITEM.keyboard) return player.sendMessage("§bКлавиатура подключена к игровому интерфейсу.");
  if (typeId === ITEM.mouse) return player.sendMessage("§bМышь подключена к игровому интерфейсу.");
}

world.afterEvents.itemUse.subscribe((event) => {
  const player = event.source;
  if (!player || !event.itemStack) return;
  if (Object.values(ITEM).includes(event.itemStack.typeId)) {
    useDevice(player, event.itemStack.typeId);
  }
});
