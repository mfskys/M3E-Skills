# Tabs — 实现规格

> 基线 **2026-12-18** / `material3` 1.5.0
> 数值来源：`PrimaryNavigationTabTokens.kt`、`SecondaryNavigationTabTokens.kt`
> 设计意图：官方站点对应页面（已融合进本文件）

## 0. 变体全集

| 变体 | Composable | 状态 | 用途 |
| --- | --- | --- | --- |
| Primary（固定） | `PrimaryTabRow` + `Tab` | ✅ | 页面级主分区切换（底部 3dp 指示条） |
| Primary（可滚动） | `PrimaryScrollableTabRow` + `Tab` | ✅ | 主分区超过 3–5 个 |
| Secondary（固定） | `SecondaryTabRow` + `Tab` | ✅ | 页面内次级分区（3dp 主色指示条 + 1dp 分隔线） |
| Secondary（可滚动） | `SecondaryScrollableTabRow` + `Tab` | ✅ | 次级分区超过 3–5 个 |
| 前置图标 | `LeadingIconTab` | ✅ | 图标在文字**之前**的 tab（`icon` 必填） |
| ~~基线~~ | `TabRow` | ⚠️ **`@Deprecated`** → `SecondaryTabRow` | 仅旧代码 |
| ~~基线可滚动~~ | `ScrollableTabRow` | ⚠️ **`@Deprecated`** → `SecondaryScrollableTabRow` | 仅旧代码 |

两类可滚动变体各有两个重载：当前可用重载含 `minTabWidth: Dp`（默认
`TabRowDefaults.ScrollableTabRowMinTabWidth` = **90dp**，不必显式传）；旧 9 参重载已
`@Deprecated(level = HIDDEN)`，只保二进制兼容，Kotlin 源码解析不会选中它，也不会产生警告。

## 1. 尺寸矩阵（源码 token）

### Primary

| Token | 值 |
| --- | --- |
| `ContainerHeight` | **48dp** |
| 带图标 + 文字时（实际高度） | **72dp**（源码 `LargeTabHeight`；token `IconAndLabelTextContainerHeight = 64dp` 当前布局未使用） |
| `ActiveIndicatorHeight` | **3dp** |
| `IconSize` | 24dp |
| `LabelTextFont` | `titleSmall` |
| `ContainerElevation` | `Level0` |
| 容器形状 | **直角**（`CornerNone`） |

### Secondary

| Token | 值 |
| --- | --- |
| `ContainerHeight` | **48dp** |
| `DividerHeight` | **1dp**（分区下方的分隔线） |
| 指示条 | `SecondaryIndicator` 默认 **3dp** 高、`primary` 色，按整 Tab 宽度滑动 |
| `IconSize` | 24dp |
| `LabelTextFont` | `titleSmall` |
| 容器形状 | 直角 |

Primary 的指示器是短条（默认 24dp 宽、3dp 高）；Secondary 也有 **3dp 主色指示条**（宽度跟随整个
选中 Tab，`matchContentSize = false`），并在整体下方保留 1dp 分隔线（`HorizontalDivider`）。

## 2. 形状

- tab 容器是**直角**（`CornerNone`）；Primary 指示条是 **3dp 圆角**（`RoundedCornerShape(3.dp)`），不是直角。不要给 tab 容器套圆角——圆角属于 chip / 按钮。

## 3. 颜色

| 元素 | 颜色（设计 token） |
| --- | --- |
| 选中 tab 文字/图标（Primary） | `primary` |
| 选中 tab 文字/图标（Secondary） | `onSurface` |
| 未选中（规范 token） | `onSurfaceVariant` |
| Primary 指示条 | `primary` |
| Secondary 分隔线 | `outlineVariant` |
| 容器背景 | `surface`（透明） |

⚠️ 源码实际默认：`TabRow` 的 `contentColor` 取 Active 色（Primary=`primary` / Secondary=`onSurface`），
而 `Tab` 的 `unselectedContentColor` 默认等于 `selectedContentColor`。想严格让未选中项用
`onSurfaceVariant`，需在 `Tab(...)` 显式传 `unselectedContentColor = MaterialTheme.colorScheme.onSurfaceVariant`。

## 4. 状态

| 状态 | 表现 |
| --- | --- |
| 未选中 | 规范 token 为 `onSurfaceVariant`；默认 `Tab` 未显式传色时继承 `selectedContentColor` |
| 选中 | Primary `primary` / Secondary `onSurface` 文字与图标；两者都有 3dp 指示条 |
| 按下 | state layer（全 tab 区域） |
| 禁用 | 降透明度，不可点 |

切换 tab 时**指示条平滑滑动**到新位置，不要瞬间跳变。

## 5. 代码

### 5.1 Primary

```kotlin
var selected by remember { mutableIntStateOf(0) }
val tabs = listOf("概览", "详情", "评论")

PrimaryTabRow(selectedTabIndex = selected) {
    tabs.forEachIndexed { i, label ->
        Tab(
            selected = selected == i,
            onClick = { selected = i },
            text = { Text(label) },
        )
    }
}
```

### 5.2 带图标

```kotlin
Tab(
    selected = selected == i,
    onClick = { selected = i },
    icon = { Icon(Icons.Filled.Home, contentDescription = null) },
    text = { Text("首页") },
)   // 高度自动变 72dp
```

### 5.3 Secondary

```kotlin
SecondaryTabRow(selectedTabIndex = selected) {
    tabs.forEachIndexed { i, label ->
        Tab(selected = selected == i, onClick = { selected = i }, text = { Text(label) })
    }
}
```

### 5.4 可滚动（分区多）

```kotlin
// ✅ Primary 可滚动
PrimaryScrollableTabRow(
    selectedTabIndex = selected,
    edgePadding = 16.dp,
    minTabWidth = 90.dp,          // 默认值 TabRowDefaults.ScrollableTabRowMinTabWidth；可省略
) {
    tabs.forEachIndexed { i, label ->
        Tab(selected = selected == i, onClick = { selected = i }, text = { Text(label) })
    }
}

// ✅ Secondary 可滚动（与上面同参，只是换成 Secondary）
SecondaryScrollableTabRow(selectedTabIndex = selected) { /* tabs；minTabWidth 默认 90dp */ }

// ⚠️ ScrollableTabRow 已 @Deprecated，编译会有警告
// ScrollableTabRow(selectedTabIndex = selected, edgePadding = 16.dp) { ... }
```

### 5.5 前置图标（LeadingIconTab）

```kotlin
LeadingIconTab(
    selected = selected == i,
    onClick = { selected = i },
    text = { Text("标签") },
    icon = { Icon(Icons.Filled.Home, contentDescription = null) },   // 必填
)
```

与 `Tab(icon = ...)` 的区别：`Tab` 的图标在**文字上方**（垂直堆叠，实际行高为
`LargeTabHeight` = **72dp**；token `IconAndLabelTextContainerHeight = 64dp` 当前布局未使用）；`LeadingIconTab` 的图标在**文字之前**（水平排列，
沿 `ContainerHeight` 48dp，不额外加高）。

## 6. 选型与设计规则

- **2–5 个**分区用固定 tab；超过 5 个考虑可滚动或改用导航栏。
- 少于 3 个 destination 时：底部导航用 tab 更好（官方对 navigation bar 的建议），但页面内分区 2 个也可以。
- 分区之间是**平级**关系，不要表达层级。
- tab 标签**短**（1–2 个词），不要换行。
- Primary 用于页面主分区（切换整个内容区）；Secondary 用于页面内次级分区。
- 不要用 tab 承载需要滚动浏览的长内容——tab 是"切换"，不是"分页滚动"。

## 7. 无障碍

| 项 | 要求 |
| --- | --- |
| 角色 | 每个 `Tab` 自带 `Role.Tab`；选中态由 `selected` 表达 |
| 标签 | 文字必须可见；纯图标 tab 需要 `contentDescription` |
| 键盘 | `Tab` 移动到 tab 组，左右方向键切换 |
| 触控目标 | 48dp 高度满足；可滚动 tab 注意宽度不要小于 48dp |
| 对比度 | 选中/未选中文字 ≥ 4.5:1；指示条 ≥ 3:1 |
| 状态保持 | 切换 tab 后返回应保留各 tab 的滚动位置 |

## 8. 淘汰与替代

| 项 | 状态 | 替代 |
| --- | --- | --- |
| `TabRow` | `@Deprecated` | `SecondaryTabRow(selectedTabIndex, ...)` |
| `ScrollableTabRow` | `@Deprecated` | `SecondaryScrollableTabRow(..., minTabWidth = ...)` |
| 圆角 tab | ❌ 设计错误 | tab 是直角，圆角是 chip 的特征 |
| 用 tab 做分页 | ❌ 用法错误 | tab 是分区切换，不是分页器 |

源码里的 `@ReplaceWith` 就是上面两条：`TabRow` → `SecondaryTabRow`，
`ScrollableTabRow` → `SecondaryScrollableTabRow`。注意替代的是 **Secondary**，不是 Primary
—— 官方认为旧的统一入口在语义上等价于次级分区。

## 9. 陷阱

1. `Tab(icon = ...)` 带图标时实际高度变 **72dp**（源码 `LargeTabHeight`；token 里写的 64dp 当前未使用），布局预留高度要按 72dp。
2. Secondary **也有 3dp 主色指示条**（整 Tab 宽度）+ 1dp 分隔线；它的选中文字/图标是 `onSurface` 不是 `primary`，别写反。
3. tab 容器是直角，套 `RoundedCornerShape` 会和 chip 混淆（Primary 指示条本身是 3dp 圆角）。
4. 可滚动变体的 `minTabWidth` 有默认值 **90dp**（`TabRowDefaults.ScrollableTabRowMinTabWidth`），不需要为了"匹配新重载"而显式传；旧 9 参重载是 `HIDDEN` 二进制兼容声明，源码不会选中它。
5. `edgePadding` 默认不是 16dp，是 `TabRowDefaults.ScrollableTabRowEdgeStartPadding`。
6. `LeadingIconTab` 的 `icon` 是**必填**参数，不是可选；只有 `Tab` 的 icon 才是可选的。
7. 切换 tab 不要销毁内容状态（用 `rememberSaveable` 或 `pagerState` 保留）。
