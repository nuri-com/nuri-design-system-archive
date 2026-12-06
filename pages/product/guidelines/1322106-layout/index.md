# Layout

- page id: `1322106`
- navigation: Product / GUIDELINES
- last updated: 2022-05-12T08:29:19.209Z
- version id: 95447270

## Anatomy

## Anatomy

**Design assets:** Anatomy

When creating a responsive layout system, it’s helpful to establish minimum and maximum dimensions for the body and margins, as well as scaling behaviour that allows each region to adapt to different form factors.

---

### Body region
The body region is used for displaying most of the content in an app. It typically contains components such as lists, cards, buttons, and images.
The body region uses scaling values for three parameters:
- Vertical and horizontal dimensions
- Number of columns
- Margins

**Design assets:** Body Region - 320, Body Region - 375


## Grid

### Responsive layout grid
Nuri's responsive layout grid adapts to screen size and orientation, ensuring consistency across layouts.

**Design assets:** layout grid

### Columns
Content is placed in the areas of the screen that contain columns.
In responsive layouts, the column width is defined with percentages, rather than fixed values. This allows content to adapt to any screen size. The number of columns displayed in the grid is determined by the breakpoint range, a range of predetermined screen sizes.

### Gutters
A gutter is a space between columns that helps separate content.
Gutter widths are fixed values at each breakpoint range. To better adapt to a given screen size, gutter widths can change at different breakpoints.
Wider gutters are more appropriate for larger screens, as they create more open space between columns.

### Margins
Margins are the space between content and the left and right edges of the screen.
Margin widths are defined using fixed or scaling values at each breakpoint range. To better adapt to the screen, the margin width can change at different breakpoints.
**For small screen 320px the main margin is 16px**
**For medium screen 375px the main margin is 24px**

---


## Spacing

## Spacing
To ensure that Nuri layouts are visually balanced, all measurements align to 8px, which corresponds to both spacing and the overall layout. Components are sized in 8px increments, ensuring a consistent visual rhythm across each screen.
Smaller elements, such as icons, can align to a 4px grid, while typography can fall on a 4px baseline grid, meaning that each line’s typographic baseline is spaced in increments of 4px from its neighbour.

**Design assets:** Spacing

---

### Spacing values
Consistent spacing is mandatory and we strongly recommend only using these sizes:
| **Value** |
| **Example of use** |
| **Note** |
| 4px |
| The margin between small headline + bodytext |
|  |
| 8px |
| The margin between interaction + text |
|  |
| 16px |
| **Most used!** |
| The padding within buttons and cards |
| Main spacing for 320px screen |
| 24px |
| The margin between sections |
| Main spacing for 375px screen |
| 32px |
|  |
|  |
| 40px |
|  |
|  |
| 48px |
|  |
|  |
| 56px |
|  |
|  |

---

### Layout Spacing
To ensure visuall balanced screens, we use different spacing for small and medium screens.

**Design assets:** spacing - layout 320px, spacing - layout 375px

---

### Component Spacing
16px is the main used spacing for most components

**Design assets:** Component spacing - card, Component spacing - button, Component spacing - radio, Component spacing - list

---


## Breakpoints

Do you have well-defined breakpoints? Documenting them here can help make it clear when and how to adjust content responsively, e.g.
![image](../../../../assets/zhapp/responsive.svg)
```css
// Small devices (landscape phones, 576px and up)
@media (min-width: 576px) {... }

// Medium devices (tablets, 768px and up)
@media (min-width: 768px) {... }

// Large devices (desktops, 992px and up)
@media (min-width: 992px) {... }

// Extra large devices (large desktops, 1200px and up)
@media (min-width: 1200px) {... }
```

## Design assets

| Item | Kind | Figma library | Size | Image | Figma JSON |
|---|---|---|---|---|---|
| layout grid | artboard | Nuri design-system | 849×731 |  |  |
| Body Region - 320 | artboard | Nuri design-system | 462×653 |  |  |
| Body Region - 375 | artboard | Nuri design-system | 558×926 |  |  |
| Anatomy | artboard | Nuri design-system | 849×653 |  |  |
| Spacing | artboard | Nuri design-system | 940×287 |  |  |
| spacing - layout 320px | artboard | Nuri design-system | 465×731 |  |  |
| spacing - layout 375px | artboard | Nuri design-system | 537×966 |  |  |
| Component spacing - card | artboard | Nuri design-system | 410×230 |  |  |
| Component spacing - button | artboard | Nuri design-system | 410×74 |  |  |
| Component spacing - radio | artboard | Nuri design-system | 410×75 |  |  |
| Component spacing - list | artboard | Nuri design-system | 410×130 |  |  |
