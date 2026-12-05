import { world } from "@minecraft/server";
import { ActionFormData, ModalFormData } from "@minecraft/server-ui";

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

function getSystem(player) {
  return player.getDynamicProperty("vmlink:system") || "Не выбрана";
}

function showComputer(player) {
  new ActionFormData()
    .title("VirtualMaster PC")
    .body("Игровой компьютер\nСистема: " + getSystem(player) + "\n\nВыбери действие:")
    .button("Включить компьютер")
    .button("Выбрать операционную систему")
    .button("Создать свою систему")
    .button("Информация об устройствах")
    .show(player)
    .then((r) => {
      if (r.canceled) return;
      if (r.selection === 0) showDesktop(player);
      if (r.selection === 1) showOSMenu(player);
      if (r.selection === 2) createSystem(player);
      if (r.selection === 3) showDevices(player);
    })
    .catch(() => {});
}

function showDesktop(player) {
  const os = getSystem(player);
  new ActionFormData()
    .title("Рабочий стол — " + os)
    .body("Добро пожаловать в игровой компьютер!\nЭто внутриигровая симуляция, а не настоящая установка ОС.")
    .button("Файлы")
    .button("Настройки")
    .button("Выключить")
    .show(player)
    .then((r) => {
      if (r.canceled) return;
      if (r.selection === 0) {
        new ActionFormData().title("Файлы").body("Папки\n• Документы\n• Изображения\n• Загрузки").button("Назад").show(player).then(() => showComputer(player)).catch(() => {});
      } else if (r.selection === 1) {
        new ActionFormData().title("Настройки").body("Система: " + os + "\nУстройство: VirtualMaster PC\nСостояние: работает").button("Назад").show(player).then(() => showComputer(player)).catch(() => {});
      } else {
        player.sendMessage("§7Компьютер выключен.");
      }
    })
    .catch(() => {});
}

function showOSMenu(player) {
  new ActionFormData()
    .title("Выбор системы")
    .body("Выбери систему для игрового компьютера:")
    .button("Windows 7")
    .button("Windows 10")
    .button("Linux")
    .button("Android")
    .button("ChromeOS")
    .show(player)
    .then((r) => {
      if (r.canceled) return;
      const systems = ["Windows 7", "Windows 10", "Linux", "Android", "ChromeOS"];
      player.setDynamicProperty("vmlink:system", systems[r.selection]);
      player.sendMessage("§aВыбрана система: " + systems[r.selection]);
      showComputer(player);
    })
    .catch(() => {});
}

function createSystem(player) {
  new ModalFormData()
    .title("Создать свою систему")
    .textField("Название системы", "Например, PUSH OS")
    .dropdown("Тип основы", ["Windows-подобная", "Linux-подобная", "Android-подобная", "Своя концепция"], 0)
    .show(player)
    .then((r) => {
      if (r.canceled) return;
      const name = String(r.formValues?.[0] || "").trim();
      const bases = ["Windows-подобная", "Linux-подобная", "Android-подобная", "Своя концепция"];
      if (!name) {
        player.sendMessage("§cВведи название системы.");
        return;
      }
      const fullName = name + " (" + bases[Number(r.formValues?.[1]) || 0] + ")";
      player.setDynamicProperty("vmlink:system", fullName);
      player.sendMessage("§aСоздана игровая система: " + fullName);
      showComputer(player);
    })
    .catch(() => {});
}

function showDevices(player) {
  new ActionFormData()
    .title("Устройства VirtualMaster")
    .body("Компьютер, три вида мониторов, планшет, телефон, клавиатура и мышь.")
    .button("Назад")
    .show(player)
    .then(() => showComputer(player))
    .catch(() => {});
}

function useDevice(player, typeId) {
  if (typeId === ITEM.link || typeId === ITEM.computer) return showComputer(player);
  const names = {
    [ITEM.monitor]: "Обычный монитор включён.",
    [ITEM.monitorWide]: "Широкоформатный монитор включён.",
    [ITEM.monitorRetro]: "Ретро-монитор включён.",
    [ITEM.tablet]: "Планшет VirtualMaster открыт.",
    [ITEM.phone]: "Телефон VirtualMaster открыт.",
    [ITEM.keyboard]: "Клавиатура подключена к игровому компьютеру.",
    [ITEM.mouse]: "Мышь подключена к игровому компьютеру."
  };
  player.sendMessage("§b" + (names[typeId] || "Устройство VirtualMaster."));
}

world.afterEvents.itemUse.subscribe((event) => {
  const player = event.source;
  if (!player || !event.itemStack) return;
  if (Object.values(ITEM).includes(event.itemStack.typeId)) {
    useDevice(player, event.itemStack.typeId);
  }
});
