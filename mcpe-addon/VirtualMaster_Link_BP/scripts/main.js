import { world, system } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";

const DEVICE = {
  link: "vmlink:virtualmaster_link",
  computer: "vmlink:computer",
  monitor: "vmlink:monitor",
  monitorWide: "vmlink:monitor_wide",
  monitorRetro: "vmlink:monitor_retro",
  smartTv: "vmlink:smart_tv",
  projector: "vmlink:projector",
  projectorBeam: "vmlink:projector_beam",
  wallScreen: "vmlink:wall_screen",
  tablet: "vmlink:tablet",
  phone: "vmlink:phone",
  keyboard: "vmlink:keyboard",
  mouse: "vmlink:mouse"
};

const pendingTaps = new Map();
const DOUBLE_TAP_TICKS = 8;

function keyFor(player, block) {
  const p = block.location;
  return player.id + ":" + block.dimension.id + ":" + p.x + "," + p.y + "," + p.z;
}

function showAndroidDesktop(player) {
  player.setDynamicProperty("vmlink:screen_open", true);
  new ActionFormData()
    .title("VirtualMaster • Android")
    .body("Подключение Virtual Master пока недоступно: у приложения нет опубликованного интерфейса для передачи видеопотока и касаний. Это меню не является настоящей Android VM.")
    .button("Приложения")
    .button("Импорт APK")
    .button("Свернуть экран")
    .show(player)
    .then((r) => {
      if (r.canceled || r.selection === 2) {
        player.setDynamicProperty("vmlink:screen_open", false);
        return;
      }
      if (r.selection === 0) showApps(player);
      if (r.selection === 1) showImportInfo(player);
    })
    .catch(() => player.setDynamicProperty("vmlink:screen_open", false));
}

function showApps(player) {
  new ActionFormData()
    .title("Приложения")
    .body("Здесь будут отображаться приложения гостевого Android после появления официального канала связи с Virtual Master.")
    .button("Назад")
    .show(player)
    .then(() => showAndroidDesktop(player))
    .catch(() => {});
}

function showImportInfo(player) {
  new ActionFormData()
    .title("Импорт APK")
    .body("Аддон не может отправить APK внутрь Virtual Master без поддерживаемого API приложения. Пока импорт выполняется штатной функцией Virtual Master.")
    .button("Назад")
    .show(player)
    .then(() => showAndroidDesktop(player))
    .catch(() => {});
}

function showComputer(player) {
  new ActionFormData()
    .title("VirtualMaster Computer")
    .body("Настоящий Android запускается отдельно в Virtual Master. Монитор Minecraft сможет показывать его экран только после появления официального канала видеопередачи.")
    .button("Открыть Android-панель")
    .button("Информация")
    .button("Выключить экран")
    .show(player)
    .then((r) => {
      if (r.canceled || r.selection === 2) {
        player.setDynamicProperty("vmlink:screen_open", false);
        return;
      }
      if (r.selection === 0) showAndroidDesktop(player);
      if (r.selection === 1) {
        new ActionFormData()
          .title("VirtualMaster Link")
          .body("3D-устройства размещаются как блоки. Прямое управление Virtual Master и трансляция его экрана требуют API от разработчика Virtual Master.")
          .button("Назад")
          .show(player)
          .then(() => showComputer(player))
          .catch(() => {});
      }
    })
    .catch(() => {});
}

function interactWithDevice(player, block) {
  const id = block.typeId;
  if (id === DEVICE.computer || id === DEVICE.link) {
    showComputer(player);
    return;
  }
  if (id === DEVICE.monitor || id === DEVICE.monitorWide || id === DEVICE.monitorRetro || id === DEVICE.smartTv || id === DEVICE.wallScreen) {
    const key = keyFor(player, block);
    const previous = pendingTaps.get(key);
    const now = system.currentTick;
    if (previous !== undefined && now - previous <= DOUBLE_TAP_TICKS) {
      pendingTaps.delete(key);
      player.setDynamicProperty("vmlink:screen_open", false);
      player.sendMessage("§7Экран монитора свёрнут.");
      return;
    }
    pendingTaps.set(key, now);
    system.runTimeout(() => {
      if (pendingTaps.get(key) !== now) return;
      pendingTaps.delete(key);
      showAndroidDesktop(player);
    }, DOUBLE_TAP_TICKS);
    return;
  }
  if (id === DEVICE.tablet || id === DEVICE.phone || id === DEVICE.projector || id === DEVICE.projectorBeam) {
    showAndroidDesktop(player);
    return;
  }
  if (id === DEVICE.keyboard) {
    player.sendMessage("§bКлавиатура отмечена как подключённая.");
    return;
  }
  if (id === DEVICE.mouse) {
    player.sendMessage("§bМышь отмечена как подключённая.");
  }
}


function interactWithHeldItem(player, itemStack) {
  if (!player || !itemStack) return;
  const id = itemStack.typeId;
  if (!Object.values(DEVICE).includes(id)) return;
  if (id === DEVICE.computer || id === DEVICE.link) {
    showComputer(player);
    return;
  }
  if (id === DEVICE.monitor || id === DEVICE.monitorWide || id === DEVICE.monitorRetro ||
      id === DEVICE.smartTv || id === DEVICE.wallScreen || id === DEVICE.tablet ||
      id === DEVICE.phone || id === DEVICE.projector || id === DEVICE.projectorBeam) {
    showAndroidDesktop(player);
    return;
  }
  if (id === DEVICE.keyboard) {
    player.sendMessage("§bКлавиатура отмечена как подключённая.");
    return;
  }
  if (id === DEVICE.mouse) {
    player.sendMessage("§bМышь отмечена как подключённая.");
  }
}

world.afterEvents.itemUse.subscribe((event) => {
  interactWithHeldItem(event.source, event.itemStack);
});

world.afterEvents.playerInteractWithBlock.subscribe((event) => {
  const player = event.player;
  const block = event.block;
  if (!player || !block || !Object.values(DEVICE).includes(block.typeId)) return;
  interactWithDevice(player, block);
});
