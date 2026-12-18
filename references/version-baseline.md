# M3E Version Baseline

Knowledge baseline date: **2026-12-18**. Sources: official AndroidX release notes
(compose-material3 page — **1.5.0 stable on 2026-11-18**; latest pre-release **1.6.0-alpha03**,
published 2026-12-16, verified via Google Maven metadata `lastUpdated 20261216`; compose core
**1.13.1** stable (2026-12-02; 1.13.0 on 2026-11-18) / **1.14.0-alpha03** alpha (2026-12-16),
per the Compose UI releases page), the Compose November '26 release blog, Compose
developer guide, and the `androidx/androidx` source tree (signatures re-verified 2026-10-23; no
material3 API changes since rc01, so those signatures hold for the 1.5.0 line; 1.6.0-alpha03 API
changes are recorded in the churn log below).

> **Which line to use?**
>
> | Goal | Use | Since |
> | --- | --- | --- |
> | **Production / stable** (recommended) | `androidx.compose.material3:material3:1.5.0` | stable 2026-11-18 |
> | **Try the newest (opt-in)** | `1.6.0-alpha03` | alpha 2026-12-16 |
> | **Legacy stable** (partial Expressive) | `1.4.0` — M3 + `MotionScheme` only | 2025-09-24 |
>
> Both 1.5.0 (stable) and 1.6.0-alpha03 (latest pre-release) are valid to use — pick stable for
> production, alpha only to preview unreleased changes. The 1.5.0 line entered beta 2026-10-07,
> reached RC 2026-11-04, and went stable 2026-11-18.

---

## 1. Version matrix (M3E-relevant)

| Component | Stable | Latest pre-release (2026-12-18) | Notes |
| --- | --- | --- | --- |
| Compose Material 3 | **1.5.0** (2026-11-18) | **1.6.0-alpha03** (2026-12-16) | Full M3E on 1.5.0+; 1.6 is alpha preview |
| Compose Material 3 Adaptive | **1.3.0** (2026-08-12) | **1.4.0-alpha03** | `NavigationSuiteScaffold`, pane scaffolds |
| Compose core (UI/Foundation/…) | **1.13.1** (2026-12-02; 1.13.0 2026-11-18) | **1.14.0-alpha03** (2026-12-16) | BOM also maps material3 + adaptive |
| Compose BOM | **`2026.12.00`** (December '26 release) | `compose-bom-alpha:2026.12.01` (2026-12-16) | BOM `2026.12.00` requires Kotlin 2.2+ and compileSdk 37.1 |
| `material-icons-core` | 1.7.8 (frozen in BOM) | — | **No longer transitive from material3 1.4.0+** |
| Navigation 3 | **1.2.2** (2026-11-18) | **1.3.0-alpha07** (2026-12-16) | Outside Compose BOM. **Artifact is `navigation3-runtime` / `navigation3-ui` — there is no `navigation3` artifact** |
| WindowManager | **1.5.1** | **1.6.0-alpha06** (2026-12-16) | Foldables |
| Lifecycle | **2.11.1** (2026-11-18) | **2.12.0-rc01** (2026-12-16) | `lifecycle-runtime-compose` — outside Compose BOM |
| Activity | **1.13.0** | **1.14.0-alpha03** | `activity-compose` — outside Compose BOM |
| `material3-a2ui` | — | 1.0.0-alpha03 (2026-12-02) | Agent-to-UI renderer — new artifact |
| `material3-ripple` | **1.5.0** | **1.6.0-alpha03** (2026-12-16) | Separate artifact, tracks the 1.5.0 / 1.6.0 lines |

### BOM coverage (verified via POM, 2026-12-18; BOM `2026.12.00` maps the 1.5.0 line)

BOM **`2026.12.00`** (December '26 release, published 2026-12-02) maps the stable line; if an older
BOM still maps an old rc, pin explicitly. Either way the same artifacts ship together:

- `androidx.compose.material3:material3` → 1.5.0
- `androidx.compose.material3:material3-adaptive-navigation-suite` → 1.5.0
- `androidx.compose.material3:material3-ripple` → 1.5.0
- `androidx.compose.material3:material3-window-size-class` → 1.5.0
- `androidx.compose.material3.adaptive:adaptive*` → 1.3.0
- core UI/runtime/foundation/animation → 1.13.1 (1.13.1 patch, 2026-12-02)

The **alpha BOM `compose-bom-alpha:2026.12.01`** (2026-12-16) maps the preview line together:
`material3` / `material3-adaptive-navigation-suite` / `material3-ripple` /
`material3-window-size-class` → 1.6.0-alpha03, `material3-a2ui` → 1.0.0-alpha03, adaptive →
1.4.0-alpha03, core UI/runtime/foundation/animation → 1.14.0-alpha03.

**Not** in the stable BOM (declare explicitly): `navigation3-runtime` / `navigation3-ui`, `window`,
`lifecycle`, `activity`, plus the alpha-line `androidx.compose.material3.adaptive:adaptive`
1.4.0-alpha03 (the stable adaptive artifacts at 1.3.0 *are* in BOM `2026.12.00`).

---

## 2. Hard compatibility constraints

### Material 3 / M3E

| Constraint | Detail |
| --- | --- |
| Icons | Since **1.4.0**, `material-icons-core` is **not** passed transitively — declare it explicitly, or use [Material Symbols](https://fonts.google.com/icons) (recommended; `androidx.compose.material.icons` is discouraged) |
| Nav label color | `NavigationBarItem` / `NavigationRailItem` selected label: `onSurface` → **`secondary`** (override with `selectedTextColor`) |
| Experimental split | **1.4.0-beta01 removed all public `ExperimentalMaterial3ExpressiveApi` APIs** from the stable line — full Expressive requires the **1.5.0** line |
| Motion | Component animations use **`MotionScheme`** since 1.4.0; get specs from `MaterialTheme.motionScheme` (not `LocalMotionScheme`, removed in alpha27) |
| ColorScheme | Immutable since 1.2.0-alpha08 — rebuild scheme, don't mutate fields |
| Surface containers | Since **1.3.0**, components default to `SurfaceContainer*` roles and are **not** affected by tonal elevation the old way |
| Focus overlay | 1.3.0: focus state overlay **0.1f**; light/dark surface & background micro-adjustments |
| Sliders | Since **alpha29**, `Slider` / `RangeSlider` `onValueChange` is **required** and its position in the parameter list changed — source-breaking. Prefer the stateful `SliderState` / `RangeSliderState` overloads |
| Emphasized typography | Since **1.6.0-alpha03**, `Typography()` / `Typography(...)` given only baseline styles derives `*Emphasized` styles from the Material emphasized type scale instead of copying the baseline styles — affects default `MaterialTheme` typography and components like `TimePicker`'s scroll field. Pass emphasized styles explicitly or use `Typography(fontFamily = ...)` |

### Compose / toolchain (context)

| Constraint | Detail |
| --- | --- |
| Compose 1.12+ | AGP ≥ 9.1.2; compileSdk API 37+ |
| Compose 1.13 (alpha/beta/rc) | compileSdk ≥ 37.1 |
| Dynamic color | API **31+** (`Build.VERSION_CODES.S`); must fall back otherwise |
| Dynamic color pairing | Always pair `primary`+`onPrimary`, `primaryContainer`+`onPrimaryContainer`. Official anti-pattern: `tertiaryContainer` + `primaryContainer` (insufficient contrast) |

---

## 3. Feature gate map (which line has what)

| Capability | Minimum version | Channel |
| --- | --- | --- |
| `MaterialTheme` (color/typography/shapes) | early M3 | stable |
| Dynamic color | early M3, API 31+ | stable |
| `MotionScheme.standard()` / `.expressive()` | 1.4.0-alpha02 (renamed from `standardMotionScheme`/`expressiveMotionScheme`) | stable in 1.4.0 |
| `MaterialExpressiveTheme`, `expressiveLightColorScheme` | 1.5.0-alpha18 (API ref also shows alpha23 additions) | 1.5.0 line |
| `ToggleButton` / FAB Menu | 1.4.0-alpha19 | 1.5.0 line |
| `ButtonGroup` | 1.4.0-alpha22 (promoted stable APIs in alpha22) | 1.5.0 line |
| `SplitButtonLayout` (no `SplitButton` composable) | 1.4.0-alpha20 | 1.5.0 line |
| Flexible TopAppBar series / `FlexibleBottomAppBar` | 1.5.0-alpha23 (graduated non-experimental) | 1.5.0 line |
| `FloatingToolbar` | 1.5.0-alpha22 | 1.5.0 line |
| `SearchBarState` + slot `SearchBar` | 1.5.0-alpha24 | 1.5.0 line |
| `carouselParallaxScrollEffect` | 1.5.0-alpha28 (promoted stable + API revised in 1.6.0-alpha03) | 1.5.0 line / stable on 1.6.0-alpha03 |
| `Shapes.full` / `Shapes.none`, `ShapeDefaults.Full` / `.None` | 1.6.0-alpha02 | 1.6.0 alpha preview — `CornerFull` / `CornerNone` overridable via `MaterialTheme.shapes` |
| `ScrollField` `flingBehavior` / `selectionAnimationSpec` | 1.6.0-alpha03 | 1.6.0 alpha preview; `ScrollFieldDefaults.Item` gains optional `modifier` |
| `Modifier.backdropBlur`, `TextureAtlas`, `Modifier.particles` (foundation) / `TestMode` (ui-test) | Compose 1.14.0-alpha03 | Compose alpha preview |
| Adaptive navigation suite (`NavigationSuiteScaffold`) | In stable BOM `2026.12.00` → 1.5.0 | stable; alpha BOM maps 1.6.0-alpha03 |
| Navigation 3 `predictivePopTransformSpec` | 1.3.0-alpha07 | nav3 alpha preview; old `predictivePopTransitionSpec` overload hidden for binary compatibility |
| `material3-ripple` (inset focus ring) | 1.5.0-alpha24 | 1.5.0 line, separate artifact |
| `PolygonShape` transform API | 1.5.0-beta01 (reworked in place) | 1.5.0 line |
| `CarouselDefaults.ItemSpacing` / `.ContentPadding` | 1.5.0-beta01 | 1.5.0 line |
| `material3-a2ui` (Agent-to-UI) | 1.0.0-alpha01 | alpha, separate artifact |
| `PolygonShape` / `MorphPolygonShape` in foundation | Compose 1.13 (BOM 2026.12.00) | stable — `PolygonShape` is a regular `Shape` usable with `Modifier.clip`; `MorphPolygonShape(start, end, progress)` animates between two polygons at draw time without recomposition |

---

## 4. 1.5.0 line volatility (read release notes before upgrading)

| Version | Notable changes |
| --- | --- |
| **1.5.0 (stable)** (2026-11-18) | **No API changes vs rc01** — promotion release. Behaviour notes carried into stable: `Slider`/`RangeSlider` stateless overloads deprecated (`onValueChange` required, use `SliderState`/`RangeSliderState`); `SecureTextField` default obfuscation mode is `TextObfuscationMode.System`; `BottomSheet` no longer auto-removes the `PartiallyExpanded` anchor (control it via `rememberBottomSheetState`); `MaterialTheme` now reads through one internal CompositionLocal and `LocalMotionScheme` is deprecated in favour of `MaterialTheme.motionScheme`; `Checkbox` sizing/alignment re-calibrated (migrate via `ComposeMaterial3Flags.isCheckboxStylingFixEnabled`); `TopAppBarDefaults` scroll behavior takes a `ScrollableState` and `isAtTop` is renamed **`isAtStart`**; horizontal `NavigationItem` high-contrast label color uses `selectedTextColorStartIconPosition`. |
| **1.6.0-alpha03** (2026-12-16) | Alpha — preview only (do not ship to production). **Behavior change**: `Typography()` / `Typography(...)` given only baseline styles now derives `*Emphasized` styles from the Material emphasized type scale instead of copying the baseline styles (affects default `MaterialTheme` typography and components such as `TimePicker`'s scroll field; pass emphasized styles explicitly, or use `Typography(fontFamily = ...)` to set a family for all styles). **API**: `Modifier.carouselParallaxScrollEffect` and `CarouselParallaxScrollEffectLayoutInfoProvider` promoted to stable; `CarouselParallaxScrollEffect` revised — removed `CarouselParallaxScrollEffectItemInfo`, `calculateItemInfo` and `orientation`, and renamed `CarouselParallaxScrollEffectState` → `CarouselParallaxScrollEffectLayoutInfoProvider`; `ScrollField` gains `flingBehavior` (with `ScrollFieldDefaults.flingBehavior`) and overridable `selectionAnimationSpec`, and `ScrollFieldDefaults.Item` gains an optional `modifier` parameter (positional callers must switch to named arguments). **Fixes**: `WideNavigationRailItem` stale label style on collapse/typography change; `TimeInput` focus wrongly jumping to minutes on two-digit-hour click/cursor move; `RangeSlider` thumbs focused twice by TalkBack. Compose core moved to 1.14.0-alpha03 in the same batch. |
| **1.6.0-alpha02** (2026-12-02) | Alpha — preview only (do not ship to production). Per the official API reference, the navigation-transition objects (`FadeThroughNavigationTransitions`, `HorizontalSharedAxisNavigationTransitions` with `transform()` / `forwardTransform()` / `backwardTransform()` / `predictiveBackTransform()` / `scrimColor`) are listed under this version; they build on compose-animation 1.14.0-alpha02 (`DeferredTransitionState` / `rememberDeferredTransition` / `DeferredAnimatedContent` / `MutableContentTransform`) and are predictive-back aware. Also in this batch: `Shapes.full` / `Shapes.none` + `ShapeDefaults.Full` / `.None` (making `CornerFull` / `CornerNone` overridable via `MaterialTheme.shapes`), `Shapes.copy()` now preserves `largeIncreased` / `extraLargeIncreased` / `extraExtraLarge`; `ComposeMaterial3RippleFlags.isBorderRendererFocusRingEnabled` (default off) and the `material3-ripple` inset focus ring migrating to `BorderRenderer`; `ButtonGroupMenuState.Saver` fixes overflow-menu state loss on configuration change; typography `letterSpacing` fixes (`displayLarge` -0.25sp, `titleMedium` 0.15sp, `bodyMedium` 0.25sp, `displayLargeEmphasized` -0.25sp, `bodyLargeEmphasized` 0.5sp); text-field `prefix` / `suffix` / `placeholder` initial-null visibility fix; Switch drag support and mid-animation reversal fix; Tooltip caret edge-rounding fix; `material3-a2ui` 1.0.0-alpha03 (A2UI dependency breakout: `A2uiMessageProcessor` moved from `compose.ui` to `compose.runtime`). Compose core moved to 1.14.0-alpha02 in the same batch. |
| **1.6.0-alpha01** (2026-11-18) | Next cycle, alpha — preview only (do not ship to production). `SliderState` / `RangeSliderState` are now `@Stable`. **Deprecated**: the `value`/`onValueChange` overloads of `TextField` / `OutlinedTextField`, plus `TextFieldDefaults.DecorationBox` / `OutlinedTextFieldDefaults.DecorationBox` — migrate to the `TextFieldState` overloads and decorator API. Bug fixes: Slider/RangeSlider (TalkBack hang, discrete precision, overlapping thumbs, nested horizontal-scroll drag), text fields (focus no longer recomposes container; `OutlinedTextFieldDefaults.tonalColors` container transparent), pickers (AM/PM refresh, large-font clipping, year-dropdown icon color), progress/LoadingIndicator (`NaN` progress → indeterminate first), `ScrollField` (item spacing 16dp, height 200dp → 120dp, no ripple/hover background), plus `ModalBottomSheet` back-press, `FloatingActionButtonMenu` first-expand composition, `ButtonGroup` fixed-width overflow crash, `DropdownMenuItem` long-text clipping. Depends on `androidx.graphics:graphics-shapes:1.1.0` and `androidx.compose.foundation:foundation:1.14.0-alpha01`. |
| **rc01** (2026-11-04) | **No API changes** — bug fixes only: `ToggleButton` pressed shape now uses the `ButtonSmallTokens.PressedContainerShape` design token instead of a hardcoded value; `RangeSlider` updates values on tap when thumbs overlap; discrete `Slider`/`RangeSlider` no longer lose floating-point precision when snapping to integer ticks; `RangeSlider` inside a horizontally scrollable container no longer scrolls the container while dragging a thumb. The whole `material3-*` set moved to rc01 together. |
| **beta02** (2026-10-21) | Release notes list **no API changes** — routine beta stabilization. `material3`, `material3-ripple` and `material3-a2ui` (1.0.0-alpha02) were bumped together. |
| **beta01** (2026-10-07) | Restored `TopAppBarDefaults.enterAlwaysScrollBehavior` `reverseLayout` overload (**deprecated**, for 1.4 compatibility); restored `SliderState` `DraggableState` and hidden-deprecated nullable-`onValueChange` `Slider`/`VerticalSlider`/`RangeSlider` overloads (binary compatibility); `CornerRounding` moved to top level with new `dp()` / `fraction()` factories; `PolygonShape.transformed()` / `scaledToFit()` removed in favour of in-place `PolygonShape.transform(PolygonShapeTransformScope.() -> Unit)` and `PolygonShape.copy()`; `HorizontalCenteredHeroCarousel` `maxItemWidth` → **`preferredItemWidth`**; new `CarouselDefaults.ItemSpacing` / `CarouselDefaults.ContentPadding` |
| **alpha29** (2026-09-23) | **Source-breaking**: `Slider` / `RangeSlider` `onValueChange` **required** and reordered; `Slider`/`RangeSlider` now handle `onValueChange` / `onValueChangeFinished` internally instead of forwarding to the state objects; `DatePicker` month-navigation now resolves in 1 frame (note: `TimeInput` still takes `TimePickerState`; there is no public `DateInput` composable) |
| alpha28 (2026-09-09) | Stateless `Slider`/`RangeSlider` overloads deprecated; `RangeSliderState` field renames (`activeRangeStart/End` → `startValue/endValue`); global `carouselParallaxScrollEffect` |
| alpha27 | Old `TopAppBarDefaults` scrollBehavior overloads removed; **`LocalMotionScheme` removed**; `RichTimePickerDialog` → `VibrantTimePickerDialog` (`richColors` → `vibrantColors`); `SelectableDropdownMenuItem` / `CheckableDropdownMenuItem` added |
| alpha26 | `ExposedDropdownMenu` → extension function on `ExposedDropdownMenuBoxScope` (**import change**) |
| alpha25 | `TonalToggleButton` → **`FilledTonalToggleButton`**; ComponentOverride API removed; `ButtonGroupScope` sealed interface. (alpha25 notes announced `SplitButtonLayout` deprecated in favour of `SplitButton`, but the final 1.5.0 source keeps `SplitButtonLayout` non-deprecated and has no `SplitButton` composable.) |
| alpha24 | `SearchBarState` stable; `material3-ripple` new library |
| alpha23 | Flexible AppBar family graduated non-experimental; ComponentOverride API removed; `TextFieldLabelPosition.Attached` deprecated |
| alpha20 | BottomSheet remember helpers unified → `rememberBottomSheetState` |
| alpha18 | `rememberWithGapSearchBarState` → `rememberSearchBarWithGapState`; MaterialExpressiveTheme opt-in helpers |

---

## 5. Suggested dependency snippet

```kotlin
// Option A — stable (recommended for production)
implementation(platform("androidx.compose:compose-bom:2026.12.00")) // Kotlin 2.2+, compileSdk 37.1
implementation("androidx.compose.material3:material3:1.5.0")
implementation("androidx.compose.material3:material3-adaptive-navigation-suite:1.5.0")
implementation("androidx.compose.material3:material3-window-size-class:1.5.0")
implementation("androidx.compose.material:material-icons-core:1.7.8") // explicit if you still use material icons

// Option B — latest pre-release (opt-in; preview only)
// implementation(platform("androidx.compose:compose-bom-alpha:2026.12.01"))
// implementation("androidx.compose.material3:material3:1.6.0-alpha03")

// Compose core / foundation / ui — pin the matching line
implementation("androidx.compose.ui:ui:1.13.1")
implementation("androidx.compose.foundation:foundation:1.13.1")
// alpha line: ui / foundation / animation 1.14.0-alpha03

// Outside the material3 set — explicit versions required:
implementation("androidx.compose.material3.adaptive:adaptive:1.4.0-alpha03")
implementation("androidx.navigation3:navigation3-runtime:1.3.0-alpha07") // + navigation3-ui if needed
implementation("androidx.lifecycle:lifecycle-runtime-compose:2.12.0-rc01")
implementation("androidx.activity:activity-compose:1.14.0-alpha03")
implementation("androidx.window:window:1.6.0-alpha06")
```

**Which to ship:** `1.5.0` is stable — safe for production and Play releases. `1.6.0-alpha03` is the
latest pre-release; use it only to try unreleased changes. `1.4.0` remains valid if you need to stay
on an older stable line with M3 + `MotionScheme` only.

---

## 6. Source-verified facts (2026-10-23)

Checked against the actual `androidx-main` source, not release-note prose:

| Fact | Detail |
| --- | --- |
| No `SplitButton` composable | The container is `SplitButtonLayout(leadingButton, trailingButton, modifier, spacing)`; halves come from `SplitButtonDefaults.LeadingButton` / `TrailingButton` (+ `Tonal*`, `Outlined*`, `Elevated*`). Do not write `SplitButton(...)`. |
| `Shapes` has 8 sizes | Add `largeIncreased`, `extraLargeIncreased`, `extraExtraLarge` to the classic 5. |
| `MaterialExpressiveTheme` params are nullable | `null` falls back to `expressiveLightColorScheme()` / `MotionScheme.expressive()` / `Shapes()` / `Typography()`; nested themes inherit instead of resetting. |
| `MotionScheme` is an interface | `standard()` / `expressive()` + `default` / `fast` / `slow` × `Spatial` / `Effects` spec functions; read via `MaterialTheme.motionScheme`. |
| `LoadingIndicator.progress` is a lambda | `progress: () -> Float`; same for `ContainedLoadingIndicator` and the wavy indicators. |
| Wavy indicator names | `LinearWavyProgressIndicator` / `CircularWavyProgressIndicator` (not `WavyProgressIndicator`). |
| `PolygonShape` package | `androidx.compose.foundation.shape.PolygonShape`; `MaterialShapes` only provides `RoundedPolygon` presets + `toShape()`. |
| `SearchBarState` transitions | `animateToExpanded()` / `animateToCollapsed()` are **suspend**; there is no `show()` / `hide()`. |
| Expressive opt-in still present on 1.5.0 | `@ExperimentalMaterial3ExpressiveApi` remains on `LoadingIndicator` / `ContainedLoadingIndicator` / `LoadingIndicatorDefaults`, `MaterialShapes` (and `toShape()` / `toPath()` / `Morph.toPath()`), `PullToRefreshDefaults.LoadingIndicator` (+ its two color properties), `SliderDefaults.Thumb`, and the HIDDEN-deprecated `DropdownMenuItem(shapes = …)` overloads. `AppBarWithSearch` is `@ExperimentalMaterial3Api`. Add opt-ins only if the compiler asks. |
| New M3E components missing from earlier docs | `ShortNavigationBar`, `ScrollField`, `AppBarRow` / `AppBarColumn`, `LoadingIndicator`, wavy progress. |

## 7. Related reading in this skill

- `references/m3e-api-signatures.md` — source-verified 1.5.0-line signatures
- `references/compose-patterns.md` — verified code patterns
- `references/official-samples.md` — where the official samples live
- `references/m3e/compose-api.md` — API gates, migration steps, version churn (+ `.en.md`)
- `references/m3e/components.md` — component inventory by version line (+ `.en.md`)
- `references/m3e/design-system.md` — theming, dynamic color, system UI (+ `.en.md`)
- `references/m3e/motion-physics.md` — MotionScheme usage rules (+ `.en.md`)
- `references/m3e/color-typography-shape.md` — color/type/shape subsystems (+ `.en.md`)
- `references/m3-vs-m3e-diff.md` — M3 ↔ M3E comparison
