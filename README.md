# EasySur-Qt for Pantheon

把 [EasySur GTK 主题](https://github.com/amonisachicken/easysur-gtk-theme) 带到
**Pantheon 上的原生 KDE/Qt 应用**：Kvantum 控件、qt6ct/qt5ct 配色、
Qt Quick/QML、Gala X11 标题栏，以及 Gala 上的真实模糊。

> EasySur is a softer WhiteSur fork. This is its **Pantheon-first** Qt layer:
> Kvantum Light/Dark, qt6ct/qt5ct palettes, Qt Quick Controls, Gala X11 frames
> and Gala blur. GNOME is supported as content-only compatibility.

> GitHub: [amonisachicken/easur-qt-theme](https://github.com/amonisachicken/easur-qt-theme)

![EasySur Qt Light](preview/light-window.png)

## 范围（先读）

**第一目标：Pantheon/Gala。** 原生 Qt6/Qt5 应用、KDE 应用、Kvantum/qt6ct/kdeglobals、
图标/字体/Konsole、Gala X11 标题栏、Gala 模糊、Light/Dark 同步。

**第二梯队：GNOME/Mutter 内容兼容。** 控件、图标、文件对话框可用；GNOME 51 的
X11 和 Wayland 窗口边框都是 Adwaita，不承诺 EasySur 标题栏。

**明确不做：** KDE Plasma（Aurorae/KWin/Plasma theme/SDDM）、Flatpak/Snap/AppImage、
原生 Wayland 的 Qt 装饰/模糊插件。其他 GTK 桌面（XFCE/Cinnamon/MATE/Budgie）
未测试。

完整边界见 [docs/scope.md](docs/scope.md)，Pantheon 就绪清单见
[docs/pantheon.md](docs/pantheon.md)。

## 特性

- **Kvantum Light / Dark**：`EasySur` 与 `EasySurDark`，覆盖按钮、输入框、菜单、
  滚动条、标签页、滑块、进度条、提示框等。
- **qt6ct / qt5ct**：把 EasySur 调色板、图标和 GTK 文件对话框接到 Qt 6 / Qt 5，
  并沿用当前 Qt 字体设置。
- **Qt Quick / QML**：通过 `qqc2-desktop-style` 让标准 QML 控件跟随 Kvantum；
  用 `kdeglobals` 让 Kirigami 的浅色/深色文字保持可读。
- **全局 X11（默认）**：安装后所有 Qt6/Qt5/KDE 应用走 XWayland，由 Gala 用 EasySur
  的 Metacity 主题画渐变标题栏，不需要逐应用 override。`./install.sh --native-wayland`
  或 `easysur-qt x11-global disable` 可退回原生 Wayland。
- **Wayland 例外**：`easysur-qt run --wayland <app>` / `easysur-qt wayland <app>`
  给需要原生 Wayland 的应用单独放行。GNOME 51 的 X11 边框是 Adwaita，不接受
  Metacity 主题；GNOME 下只保证内容一致。
- **Light/Dark 切换**：`easysur-qt light|dark|sync|toggle`；可选的 gsettings 监听。
- **强调色**：`default/blue/purple/pink/red/orange/yellow/green/grey`，同时切换
  Kvantum、qt6ct/qt5ct 和 KDE 配色；Light/Dark 会保留当前强调色。
- **Nord / solid**：`easysur-qt scheme nord` 切换到 GTK Nord 调色板；
  `easysur-qt solid on` 使用不透明 Kvantum 变体。
- **安装/卸载可回滚**：首次安装保存原始配置，卸载时恢复。
- **单应用 X11 override（例外）**：全局 X11 后通常不需要；`override` 仅用于个别
  需要特殊 `QT_QPA_PLATFORM`/`QT_STYLE_OVERRIDE` 的应用。
- **KDE 集成**：`kdeglobals` 写入 Kvantum 控件风格、EasySur 配色和 WhiteSur 图标主题；
  Konsole 附带 Light/Dark 配色方案。
- **Gala 模糊**：X11/XWayland 的 Qt 窗口通过 `_MUTTER_HINTS` 请求 Gala 对透明区域
  做真实背景模糊；`easysur-qt blur enable` 启用，`blur disable` 关闭。**仅 Gala**。

## 截图

| Light（X11 标题栏） | Dark 内容 |
|:--|:--|
| ![Light](preview/light-window.png) | ![Dark](preview/dark-content.png) |

| QML Light | QML dark |
|:--|:--|
| ![QML light](preview/qml-light.png) | ![QML dark](preview/qml-dark.png) |

GNOME 51.2 / Mutter（第二梯队内容兼容，headless 实测；同一套 Kvantum 内容）：

| GNOME X11/XWayland（Mutter/Adwaita 边框） | GNOME 原生 Wayland（Qt Adwaita CSD） |
|:--|:--|
| ![GNOME X11](preview/gnome-x11.png) | ![GNOME Wayland](preview/gnome-wayland.png) |

左侧是 GNOME 51 的 Mutter/Adwaita X11 边框；右侧是原生 Wayland 下 Qt 自绘的
Adwaita CSD。两者都是 Adwaita 边框——实测 Mutter 51 忽略
`org.gnome.desktop.wm.preferences theme`，GNOME 下无法用 EasySur 的 Metacity
资产替换 X11 边框。两边的内容都来自 Kvantum/qt6ct，这是 GNOME 上实际能保证的一致性。

真实应用：Gwenview（Qt 6 / KDE）：

![Gwenview](preview/gwenview-light.png)

Konsole（EasySur 配色方案 + X11 标题栏）：

![Konsole](preview/konsole-light.png)

Koko（Kirigami/QML）：

![Koko](preview/koko-light.png)

KCalc（桌面 override：X11 标题栏 + Fusion 内容）：

![KCalc](preview/kcalc-light.png)

## 依赖

Arch Linux：

```bash
sudo pacman -S kvantum qt6ct qt5ct qqc2-desktop-style
sudo pacman -S kvantum-qt5        # Qt5 应用（qBittorrent 等）需要；强烈建议安装
```

- Arch 的 `kvantum` 包只带 Qt6 引擎；Qt5 控件需要单独的 `kvantum-qt5`。
  Pantheon 上的 Qt5 应用（qBittorrent 等）如果没有它，仍会用 qt5ct 的 EasySur 调色板、
  GTK 文件对话框和 X11 标题栏，但控件本身是 Fusion，不是 Kvantum。
  `easysur-qt doctor` 会明确警告这一项。
- `python3` 与 `gsettings` 用于安装/同步。
- `qqc2-desktop-style` 只在需要 QML 主题时需要；它会把 KDE 的 QML 依赖带进来。
- 第一梯队是 **Pantheon/Gala**；GNOME/Mutter 是内容兼容的第二梯队。其他 GTK
  桌面未测试。

## 安装

```bash
cd easysur-qt
./install.sh
```

常用选项：

```bash
./install.sh --theme light        # 强制浅色
./install.sh --theme dark         # 强制深色
./install.sh --native-wayland     # 不强制 X11，Qt 应用走原生 Wayland
./install.sh --no-x11-global      # 同上（别名）
./install.sh --no-env             # 不写 environment.d，只安装文件
./install.sh --no-qt5             # 不安装 Qt5 配置
./install.sh --with-autostart     # 登录时自动同步 GTK 的 Light/Dark
./install.sh --with-blur          # 启用 Gala 模糊守护进程并写入自启动
```

安装会写入：

```
~/.config/Kvantum/EasySur{,Dark}
~/.config/qt6ct/easysur-{light,dark}.conf
~/.config/qt5ct/easysur-{light,dark}.conf
~/.local/share/color-schemes/EasySur{,Dark}.colors
~/.config/kdeglobals                 # [Colors:*] 与 ColorScheme
~/.local/bin/easysur-qt
~/.config/environment.d/90-easysur-qt.conf
  # 默认包含 QT_QPA_PLATFORM=xcb（全局 X11）
```

第一次安装会备份原有的 `qt6ct.conf`、`qt5ct.conf`、`kdeglobals`、`kvantum.kvconfig`，
卸载时恢复。

安装后：

```bash
# 当前会话立即生效（新开的 Qt 应用）
eval "$(easysur-qt env)"

# 全局 X11 的 environment.d 需要注销/重新登录才生效
easysur-qt status
# 不想全局 X11：
easysur-qt x11-global disable
```

> 如果 `~/.local/bin` 不在 `PATH`，可以 `eval "$(easysur-qt env)"`，或用绝对路径
> `~/.local/bin/easysur-qt`。

## 使用

```bash
easysur-qt status                       # 当前变体、Kvantum、配置路径
easysur-qt light
easysur-qt dark
easysur-qt toggle
easysur-qt sync                         # 跟随当前 GTK 桌面（Pantheon/GNOME）的主题
easysur-qt doctor                       # 检查依赖/激活链路

easysur-qt run --wayland gwenview        # 例外：这个应用走原生 Wayland
easysur-qt wayland gwenview              # 同上，简写
easysur-qt run --qt5 qbittorrent         # Qt5 应用（默认 X11）
easysur-qt run --qt5 --wayland qbittorrent
easysur-qt run --x11 --style Fusion kcalc   # 强制某个风格
easysur-qt x11-global status             # 全局 X11 开关状态
easysur-qt x11-global disable            # 退回原生 Wayland（重登生效）
easysur-qt x11-global enable             # 重新启用全局 X11（重登生效）
easysur-qt override kcalc --style Fusion    # 例外：单应用 override
easysur-qt override --kde                   # 例外：KDE 批量 override（全局 X11 下多余）
easysur-qt override --remove --kde
easysur-qt override --remove kcalc
easysur-qt blur enable                     # 启动模糊守护进程 + 自启动（仅 Gala）
easysur-qt blur status
easysur-qt blur disable
easysur-qt env --wayland                 # 给当前 shell 打印 export
```

**切换 Light/Dark 后要重启正在运行的 Qt 应用。** Qt 不会在运行时重新加载 QSS/SVG。

### 自动同步

```bash
easysur-qt autostart enable    # 登录时启动 gsettings 监听
easysur-qt autostart disable
easysur-qt watch               # 前台运行监听（调试用）
```

监听只更新配置文件；已经运行的应用仍需重启。X11 标题栏由窗口管理器在登录时读取
GTK/Metacity 主题，所以 **切换 GTK Light/Dark 后，标题栏要重新登录才会变**。

## 标题栏：Wayland 与 X11

这是本次移植最重要的边界：

| 模式 | 标题栏 | 命令 | 代价 |
|:--|:--|:--|:--|
| Pantheon 默认（全局 X11） | Gala 使用 EasySur 的 GTK/Metacity 主题绘制 | 安装后重登，或 `run --x11` | 失去原生 Wayland（分数缩放、部分手势/屏幕共享等） |
| Pantheon 原生 Wayland（例外） | Qt 自绘 Adwaita CSD，平面浅灰 | `--native-wayland` / `run --wayland` | 标题栏不是 EasySur 渐变 |
| GNOME Wayland | Qt 自绘 Adwaita CSD | 正常启动 | 标题栏是 Adwaita，不是 EasySur |
| GNOME X11 / XWayland | Mutter 51 的 X11 边框也是 Adwaita；实测 `wm.preferences theme` 不生效 | 正常启动或 `run --x11` | 没有 EasySur 边框；X11 只用于兼容 |

原因：GTK 桌面的 Wayland 没有让 Qt 使用服务器端装饰的通用机制，Kvantum 只画窗口内容，
不画窗口装饰。Pantheon 的 Gala 会按 GTK 主题画 X11 边框；GNOME 51 的 Mutter 使用
Adwaita 画 X11 边框，且不读取 Metacity 主题设置，所以 GNOME 下不能得到 EasySur
渐变标题栏。这是 GNOME 51 的平台限制，不是 Qt 主题能补的。

Pantheon 上默认就是全局 X11，因此不需要再逐应用配置标题栏；只有需要原生
Wayland 的应用才用 `--wayland`。GNOME 下 `--x11` 不会带来 EasySur 标题栏。

> **分数缩放/多显示器注意**：X11 不支持逐显示器分数缩放。如果你的 Pantheon
> 使用 125%/150% 缩放或多屏不同缩放，建议 `--native-wayland`，或只对少数
> 需要标题栏的应用用 `run --x11`。`easysur-qt doctor` 会给出警告。

给桌面启动器加 X11 模式，可把 `Exec=` 改成：

```ini
Exec=env QT_QPA_PLATFORM=xcb /usr/bin/你的应用 %U
```

（如果原 `Exec` 已经带 `env`，把变量合并进去。）

## Qt 5

Qt6 的全局环境是 `QT_QPA_PLATFORMTHEME=qt6ct`；Qt5 应用不会加载 Qt6 的插件。
因此 Qt5 应用用包装器：

```bash
easysur-qt run --qt5 <app>
```

这样会设置 `QT_QPA_PLATFORMTHEME=qt5ct`，读取 `~/.config/qt5ct` 中的 EasySur 配置。
Qt5 控件需要 `kvantum-qt5`；`easysur-qt doctor` 会显示 Qt5 引擎是否就绪。

菜单里的 Qt5 应用可以用批量 override：

```bash
easysur-qt override --qt5            # 检测并覆盖直接链接 Qt5 的原生应用
easysur-qt override --remove --qt5
```

注意：Arch 的 VLC 3.0 是 **Qt6**（Qt UI 在 `libqt_plugin.so` 里），会走全局
qt6ct/Kvantum，不应被 `--qt5` 强制。Qt5 的 QML 应用不在当前覆盖范围内。

## 强调色

安装器会同时安装 `default` 和 8 个强调色变体（blue/purple/pink/red/orange/
yellow/green/grey）。切换：

```bash
easysur-qt accent list
easysur-qt accent purple
easysur-qt accent default
easysur-qt accent status
```

它会同步：

- Kvantum theme（例如 `EasySur-purple` / `EasySurDark-purple`）
- `qt6ct` / `qt5ct` 调色板（例如 `easysur-purple-light.conf`）
- KDE `ColorScheme`（例如 `EasySur-purple`）

`easysur-qt light` / `dark` 会保留当前强调色。强调色只作用于 Qt/KDE 侧；GTK 主题的
强调色仍由 EasySur GTK 自己选择。

## Nord / solid

```bash
easysur-qt scheme standard      # 默认
easysur-qt scheme nord          # Nord 调色板（Light/Dark + 全部强调色）
easysur-qt solid on             # 不透明窗口/菜单
easysur-qt solid off            # 恢复半透明
easysur-qt status               # 显示 accent / scheme / opacity
```

- **Nord** 使用 EasySur GTK 的 Nord 基础色和 Nord 强调色；Kvantum 会生成
  `EasySur-nord-<accent>`，palette 是 `easysur-nord-<accent>-light.conf`，KDE
  scheme 是 `EasySur-Nord-<accent>`。
- **solid** 在安装时生成 `<theme>-solid` Kvantum 变体：关闭
  `translucent_windows`、`blurring`、`popup_blurring`，并把窗口/菜单透明度设为 0。
  palette 和 KDE scheme 不变。
- `light` / `dark` / `accent` / `scheme` / `solid` 会互相保留当前设置。

![Nord + purple + solid](preview/nord-solid.png)

## QML / Qt Quick

安装器会设置：

```bash
QT_QUICK_CONTROLS_STYLE=org.kde.desktop
```

`qqc2-desktop-style` 会用当前 QStyle（Kvantum）来画标准控件。深色 QML 还需要
Kirigami 的颜色，所以安装器同时维护 `~/.config/kdeglobals` 里的 `[Colors:*]` 和
`ColorScheme`；否则深色下 QML 文字会仍然是深灰色。

不是所有 QML 应用都会跟随：如果应用自己 `QQuickStyle.setStyle(...)` 或使用自定义
控件，它可能保持自己的样式。

## KDE 应用

EasySur-Qt 对 KDE 应用的覆盖分四层：

1. **控件/配色**：`~/.config/kdeglobals` 写入 `[KDE] widgetStyle=kvantum`
   （以及旧的 `[General] widgetStyle`）、`ColorScheme=EasySur` 和 `[Colors:*]`。
2. **图标**：写入 `[Icons] Theme=...`；浅色用当前 GTK 图标主题（默认
   `WhiteSur-light`），深色在 WhiteSur 系列下切到 `WhiteSur-dark`。WhiteSur 图标
   主题继承 `hicolor,breeze`，缺图标会回退。
3. **标题栏**：默认全局 X11，KDE 应用启动后由 Gala 画 EasySur 标题栏；不需要
   再跑 `override --kde`。该命令保留给例外应用。
4. **Konsole**：安装时自动装 `EasySur.profile` / `EasySurDark.profile` 及配色方案，
   并把 Konsole 默认 profile 指向它们；Light/Dark 切换会同步更新。

KDE 6.3+ 的 `KStyleManager` 会从 `kdeglobals` 的 `[KDE] widgetStyle` 读取控件风格；
如果没设置，它会回退到 Breeze（看起来很像 Adwaita）。EasySur-Qt 会写入
`widgetStyle=kvantum`，所以 Gwenview 这类 KDE 应用会走 Kvantum。

已验证的应用：

| 应用 | 类型 | 结果 |
|:--|:--|:--|
| Gwenview | Widgets / KIO | Kvantum + EasySur 配色 + 图标 |
| Konsole | Widgets + 终端 | UI 跟随；终端使用 EasySur Light/Dark 配色 |
| Koko | Kirigami / QML | 跟随 qqc2-desktop-style + kdeglobals |
| Smb4K | Widgets | 整体跟随；KDE 的 header 区域仍有少量灰底 |
| Kcalc | Widgets + 自定义键盘 | desktop override 使用 Fusion，标题栏 EasySur |
| Krita | 自定义主题 | 标题栏/图标跟随；内部 UI 仍由 Krita 自己的 `kritarc Theme` 控制 |

Krita 的 `~/.config/kritarc` 里是 `Theme=KvSimplicityTurquoise`，这是 Krita 自己的
主题系统，不会自动跟随 EasySur；如果希望 Krita 内部也接近，需要在 Krita 设置里
换一个更中性的主题，或单独做 Krita 主题。

KCalc 比较特殊：它用自定义的 `StyledPanel` 包住计算器键盘，Kvantum 下这块面板会
偏灰。推荐给 KCalc 单独用桌面 override，并强制 Fusion：

```bash
easysur-qt override kcalc --style Fusion
```

效果是 EasySur 标题栏 + 浅色 Fusion 计算器；不影响其他 Qt 应用。如果你更在意
和其他应用一致的 Kvantum 风格，可以去掉 `--style Fusion`，但 KCalc 的键盘面板
会保持 KDE 自己的灰色外观。

## 模糊（Gala）

Gala 8.6 的 `BlurManager` 支持 X11 的 `_MUTTER_HINTS`：

```text
blur=left,right,top,bottom,clip_radius
```

Kvantum 自己的 `blurring=true` 是给 KWin 的，Gala 不读 KDE 的 blur 协议，所以在
Pantheon 上原本只有半透明、没有真实模糊。EasySur-Qt 用一个很小的用户级守护进程
扫描 X11/XWayland 的 Qt 窗口，把 `_MUTTER_HINTS=blur=0,0,0,0,12` 写到窗口上；
Gala 会在窗口后面插入 `BackgroundBlurEffect`，半透明菜单、弹窗、非活动窗口就会
真正模糊背景。

```bash
easysur-qt blur enable     # 启动并写入 ~/.config/autostart
easysur-qt blur status
easysur-qt blur disable    # 停止并清除已有的 blur hint
```

说明：

- **只对 Gala 生效**。Gala 8.6 有 `_MUTTER_HINTS` 的 BlurManager；GNOME/Mutter、
  XFCE/xfwm4、Cinnamon/Muffin 没有等价物，所以本主题不承诺这些桌面上的窗口模糊。
- **只对 X11/XWayland 的 Qt 窗口生效**。原生 Wayland 的 Qt 窗口没有对应的 Qt API；
  默认全局 X11 后，所有 Qt 窗口都能用上模糊。
- 默认安装已经启用全局 X11；如果改用 `--native-wayland` 或
  `easysur-qt x11-global disable`，就只会剩下原生 Wayland 的 Qt 窗口，没有模糊。
- 守护进程只处理进程映射里含 `libQt6`/`libQt5`/`libKF6`/`libKF5` 的窗口；不碰
  GTK/终端等其他 X11 窗口。
- 模糊的是窗口**后面**的背景；窗口本身不透明的地方看不到效果，透明菜单/弹窗/
  非活动窗口才会显示。Kvantum 的菜单透明度和非活动窗口透明度已经打开。
- 不需要后台进程时随时 `blur disable`。注意：Gala 的 X11 `_MUTTER_HINTS` 只有
  “加 blur”路径，没有“移除 blur”路径；已经打开的窗口会保留模糊到关闭为止，
  新窗口不再加。想立刻恢复，需要重启对应应用。

## 已知限制

- 浅色 Kvantum 的 **默认按钮** 是加粗白底，不是 EasySur GTK 的实心蓝；深色主题则是
  实心蓝。这是 WhiteSur Kvantum 浅色 SVG 缺少 `button-default*` 资产导致的，后续
  可以补。
- 深色复选框/单选框的对比度经过调色，但不保证与 GTK 完全一致。
- 使用自定义 QSS/自绘控件的应用（如 OBS、VLC 的部分窗口、Krita）只会部分跟随。
- KDE 应用默认也走全局 X11，不需要再跑 `override --kde`；这个命令只保留给例外。
  只有 Pantheon 的 Gala 会用 EasySur 画 X11 边框；GNOME 51 的 X11 边框仍是
  Adwaita。
- **分数缩放/多屏不同缩放**：全局 X11 不支持逐显示器分数缩放；`doctor` 会警告。
  这类机器建议 `--native-wayland`，或只对需要标题栏的应用用 `run --x11`。
- Smb4K 等 KDE header 区域的灰底来自应用自己的 KDE 部件；不影响主体配色。
- 深色下个别 KDE symbolic 图标（例如 Gwenview 的空视图工具栏）仍可能走 Breeze
  fallback，对比度取决于窗口是否 active；主体文字和控件不受影响。
- 新装 KDE 应用默认就会走全局 X11，不需要额外 override；例外应用才用
  `run --x11` / `run --wayland`。
- 模糊只覆盖 X11/XWayland Qt 窗口；原生 Wayland Qt 应用没有模糊，除非写 Wayland
  背景效果插件。
- 全局 X11 模糊会让 Gala 为每个 Qt 窗口创建 blur actor；如果 GPU 占用明显，用
  `easysur-qt blur disable` 关闭，或只对个别应用用 `run --x11`。
- 全局 X11 是默认：所有 Qt 应用失去原生 Wayland。需要 Wayland 屏幕共享/分数
  缩放时用 `--native-wayland`，或只对相关应用 `run --wayland`。
- Flatpak / Snap / AppImage 明确不在范围内；只覆盖原生发行版包。
- Qt 侧已带 9 种强调色 + Nord + solid；GTK 主题的 Nord/强调色不会自动同步。
- solid 只关闭 Kvantum 的半透明；Gala blur 守护进程仍可运行，但不透明窗口看不到
  模糊。完全不想跑模糊时用 `easysur-qt blur disable`。
- KDE Plasma 专属部分（Aurorae、Plasma desktop theme、SDDM）不在本仓库；
  KDE 应用只作为 Qt 应用处理。第一梯队是 Pantheon，GNOME 仅内容兼容。
- GNOME 下原生 Wayland 使用 Qt Adwaita CSD；GNOME 51 的 X11/XWayland 边框也是
  Adwaita（Mutter 忽略 Metacity 主题），因此 GNOME 上只保证 Qt 内容一致，不保证
  EasySur 标题栏。
- 测试环境：Pantheon/Gala 8.6.2（主目标）；GNOME 51.2 / Mutter（第二梯队，
  headless 内容兼容测试）。Qt 6.12.1、Kvantum 1.1.9、qt6ct 0.11、qt5ct 1.9、
  qqc2-desktop-style 6.32。
- GNOME 51 的 Mutter 不读 `org.gnome.desktop.wm.preferences theme`；试图用
  EasySur 的 metacity-1 资产替换 X11 边框不会生效。0.4.1 已移除误导性的
  `x11-wm-theme` 命令。

## 卸载

```bash
easysur-qt uninstall
# 或
./uninstall.sh
```

会删除安装的文件，并恢复第一次安装时备份的 `qt6ct.conf`、`qt5ct.conf`、
`kdeglobals`、`kvantum.kvconfig`。环境文件、自动启动项、Kvantum 主题目录也会移除。

## 开发

- `tools/make_palettes.py`：从 EasySur token 生成 qt6ct/qt5ct 调色板和 KDE `.colors`。
- `tools/recolor_dark.py`：把导入的 WhiteSurDark SVG 强调色对齐到 `#0860f2`。
- `libs/qtconfig.py`：保留注释的 INI 行编辑器。
- `libs/kdeglobals.py`：把 `.colors` 合并进 `kdeglobals`，保留其他 KDE 设置。

Kvantum 资产来自 [WhiteSur-kde](https://github.com/vinceliuice/WhiteSur-kde)
（commit `cf4df59`），在其基础上改色、改透明度、调整深色窗口底色并重命名。
上游是 GPL-3.0，因此本仓库也按 GPL-3.0 发布；EasySur GTK 本身是 MIT，两个项目
独立分发。

## License

GNU GPL v3.0。见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。
