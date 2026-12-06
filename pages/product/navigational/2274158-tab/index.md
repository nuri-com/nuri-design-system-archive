# Tab

- page id: `2274158`
- navigation: Product / Navigational
- last updated: 2022-05-02T09:50:42.513Z
- version id: 95446811

---
title: Tab
url: 
introduction: Use tabs to allow users to navigate easily between views within the same context.
---

# Usage
## Size and Padding

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=794:30884">

![](../../../../assets/mcp/1e5e693f2a3b17c4ead921701c530ac3eeb24803eb65a5ffffa9e632c4301535.png)

**Size and Padding - Tab**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #FFFFFF |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 660 px; H: 383 px |
| Opacity | 100% |

</design>

---

### Types

#### Fixed Tabs

Fixed tabs display all tabs on one screen, with each tab at a fixed width. The width of each tab is determined by dividing the number of tabs by the screen width. They don’t scroll to reveal more tabs; the visible tab set represents the only tabs available.

When using fixed tabs, ensure they can all be seen on mobile, without truncating their text. Don’t use more than four fixed tabs at once.

| Rule | Image | Caption | Description |
|:--- |:--- |:--- |:--- |
| Do |![](../../../../assets/mcp/8fbfa468f1752c281501056caf26c0ce42b85f7c8cb6665c3190c76a70aa9807.png) | | The width of tabs is evenly distributed over the screen width |
| Don't |![](../../../../assets/mcp/c27ceb69ef4b20b6b59c2f7c37d7f12eee5d7a9ed1798a04ef6d371ab4c6962c.png) | | Do not place tabs left aligned |

#### Scrollable tabs

When a set of tabs cannot fit on the screen, use scrollable tabs. Scrollable tabs can use longer text labels and a larger number of tabs. Scrollable tabs are displayed without fixed widths. They are scrollable, such that some tabs will remain off-screen until scrolled.

| Rule | Image | Caption | Description |
|:--- |:--- |:--- |:--- |
| Do |![](../../../../assets/mcp/e9d53400fb71a5da1a8cbf1854b053bef99079aa4368461adb7e27337d823427.png) | | Keep the space between the tabs and make them scrollable |
| Don't |![](../../../../assets/mcp/91a661ab1cd6036d893aeef10d8014a7e9be809f53535e6f38c939d6481bc9ca.png) | | Do not reduce the space between the tabs |

---

## Guidelines

* Do not nest a tab group within another tab group.
* Make sure that the relationship between a tab and its content is clear by clearly delineating the container.
* Do not use tabs for sequential content.
---

# Overview
## Introduction

Tabs organize related content and allow navigation between the groups of content within a container on the same page.

Tabs are displayed in a single row, with each tab connected to the content it represents. As a set, all tabs are unified by a shared topic.

## Anatomy

Tabs align left and bottom border expands to the full width of the container.

<design>

![](../../../../assets/mcp/ba25c85c718b8814b3357d56939af18cb589e7ab1dbf4640d4e844c052c8fa27.png)

**Anatomy - Tab**

</design>

---

### States

Tab items have three states available – **enabled, hovered and active**. When a tab item is active the container displays the content for that tab. Only one tab item within a tab group can be active.

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=796:30924">

![](../../../../assets/mcp/05b03605ee5b527587a5db93275f0e343985d786d97f4970f318b7cc54983b3c.png)

**State**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 126 px; H: 176 px |
| Opacity | 100% |

</design>
---

## Design assets

| Item | Kind | Figma library | Size | Image | Figma JSON |
|---|---|---|---|---|---|
| Size and Padding - Tab | artboard | Nuri design-system | 660×383 |  |  |
| State | artboard | Nuri design-system | 126×176 |  |  |
| Anatomy - Tab  | artboard | Nuri design-system | 660×250 |  |  |
| Rule 2 DO - Tab | artboard | Nuri design-system | 366×307 |  |  |
| Rule 2 DONT - Tab | artboard | Nuri design-system | 366×307 |  |  |
| Rule 1 DONT - Tab | artboard | Nuri design-system | 366×307 |  |  |
| Rule 1 DO - Tab | artboard | Nuri design-system | 366×307 |  |  |
