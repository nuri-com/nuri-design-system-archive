# Bottom Sheet

- page id: `2239105`
- navigation: Product / Content Display
- last updated: 2022-05-02T09:46:32.548Z
- version id: 95446680

---
title: Bottom Sheet
url: 
introduction: Bottom sheet is a container that presents additional information to a user in an overlay.
---

# Usage
## Size and Padding

### Scaling 

On mobile devices, bottom sheets extend across the width of a screen and are elevated above the primary content. 

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=733:13415">

![](../../../../assets/mcp/fb606d0c91bb528e0d531051914bfbde29b43753b311219ba5e7acb90648cc70.png)

**Size and Padding - Bottom Sheet**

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
| Size | W: 802 px; H: 476 px |
| Opacity | 100% |

</design>

### Behaviour

**Elevation and scrim**

Modal bottom sheets have a default elevation of 16dp. This elevation allows them to appear over most UI elements and allows them to be pulled up in front of the entire UI to display more options.

A modal bottom sheet causes all content and UI elements behind it to display a scrim, which indicates that they will not respond to user interaction. Tapping the scrim dismisses both the modal bottom sheet and scrim from view.

### **Visibility**

To provide initial access to its top actions, the initial vertical position of modal bottom sheets is capped at 50% of the screen height.

Modal bottom sheets whose contents exceed 50% of the screen height can then be pulled across the full screen, scrolling internally to access their remaining items.

| Sheet height | Visibility and behaviour |
| --- | --- |
| Under 50% of screen height | Visible at full height |
| 50 to 100% of screen height | Partially visibility at 50% of the screen height. On scroll or surface tap, reveal full sheet. |
| Greater than or equal to 100% of screen height | Partially visible at 50% of the screen height. On scroll or container tap, move to the top of screen and scroll contents internally. Add internal action to close. |

### **Control**

Modal bottom sheets appear when triggered by a user action, such as tapping a button or an overflow icon. They can be dismissed by:

* Tapping a menu item or action within the bottom sheet
* Tapping the scrim
* Swiping the sheet down
* Using a close affordance within the bottom sheet’s top app bar, if available

---

### Rules

| Rule | Image | Caption | Description |
|:--- |:--- |:--- |:--- |
| Do |![](../../../../assets/mcp/a6c6bb6bffde70e3cecdc7a5ee5a45f7e3f563d3f872d7ce5bae631cdb4ca624.png) | | - Component "Detail / Item" have a white background |
| Don't |![](../../../../assets/mcp/75311124ee29f7cc486771892a9edba8f3cf30a534ed785474c5965e147ff2c7.png) | | - Do not mix components 
- Do not place standart list element on white background |
| Do |![](../../../../assets/mcp/8abd66c0acf47214e571a78ae487ddc910977afeb7ba08bba510d55af393b883.png) | | - Links are marked with a arrow icon |
| Don't |![](../../../../assets/mcp/669dc49057532ef885bc17be5c4e43aae85604fbc19848032e4677416a66c6c1.png) | | - Do not show links without icon |
| Do |![](../../../../assets/mcp/70f30cc71700b67d2a613b80e746839c4b9ede0a3718e6bdaaccb6fdabe7dd7c.png) | | - Stick with the font colors from the component |
| Don't |![](../../../../assets/mcp/2f596842ff9e830b63a845cfa88528ba30ccd9965712fee7183c9ec0cfe14a49.png) | | - Do not choose other colors for the font |
| Do |![](../../../../assets/mcp/51b71f7dd69d31d7cdf68da69a84371c6579187ced321e4b8f83b1ac21ef30f1.png) | | - Stick with the font size from the components |
| Don't |![](../../../../assets/mcp/5a6eb455e0e09ee1f766f9aeea14453f914fee689c7f365522271178349427e5.png) | | - Do not enlarge the font size. Keep it simple |
---

# Overview
## Introduction

Bottom sheets present a set of choices while blocking interaction with the rest of the screen. They are an alternative to inline menus and simple dialogues on mobile, providing additional room for content, iconography, and actions.

## Anatomy

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=733:13395">

![](../../../../assets/mcp/4b9eb510b331b2fb10e4b702569f1e3ae6e32f318323f75f3de390268282d012.png)

**Anatomy - Bottom Sheet**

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
| Size | W: 802 px; H: 434 px |
| Opacity | 100% |

</design>

---

### Bottom sheet element

Bottom sheets can be built out of the following elements: 

* **Titel**
* **List** **element**
 * Icon left 
 * Text (mandatory)
 * Subline 
 * Link icon 
* **1-2 Button**

---

### Example list elements

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=737:14761">

![](../../../../assets/mcp/6a511959f038cc1edd65893d05bb68b315eef42a5fd6f22b050ca000fab302c2.png)

**List**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #F0F0F0 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 340 px; H: 96 px |
| Opacity | 100% |

<notes>

Type: default

Cashback: default

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=737:14760">

![](../../../../assets/mcp/b3083a690335e2dc48910150d5b93a5dcb0e7c5c70797bd586d3ee48170c2462.png)

**List**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #F0F0F0 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 340 px; H: 135 px |
| Opacity | 100% |

<notes>

Type: default

Cashback: default

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=736:14413">

![](../../../../assets/mcp/01742c141371a6564476ab48de40d26ceccf5ce6864d052d2e93583bcf018133.png)

**Details / Item**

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
| Size | W: 288 px; H: 96 px |
| Opacity | 100% |

<notes>

Type: default

Icon: off

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=736:14414">

![](../../../../assets/mcp/ca8862d81ab93b522b0a129f66e2d2ab2a59380bc9e7d4e942745b4a8247b866.png)

**Details / Item**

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
| Size | W: 288 px; H: 96 px |
| Opacity | 100% |

<notes>

Type: default

Icon: on

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=736:14415">

![](../../../../assets/mcp/a69fafdc6c4b29a267a08372fa6de9fdd94c1136576b8c45c7835ff4de6e3978.png)

**Details / Item**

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
| Size | W: 288 px; H: 96 px |
| Opacity | 100% |

<notes>

Type: default

Icon: on

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=736:14416">

![](../../../../assets/mcp/b9158fa26f35940d09945f467b5f49e414da873225cb3111140c909c19e28cd5.png)

**Details / Item**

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
| Size | W: 288 px; H: 72 px |
| Opacity | 100% |

<notes>

Type: inline

Icon: off

</notes>

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=736:14417">

![](../../../../assets/mcp/3e295b4a0df7da09c95d221c50e2dcff80d5c6538ab26f8c3bca1a0ffd7549e7.png)

**Details / Item**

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
| Size | W: 288 px; H: 96 px |
| Opacity | 100% |

<notes>

Type: multi

Icon: off

</notes>

</design>
---

## Design assets

| Item | Kind | Figma library | Size | Image | Figma JSON |
|---|---|---|---|---|---|
| DO 4 Example Text | artboard | Nuri design-system | 320×568 |  |  |
| DONT 2 Example Link  | artboard | Nuri design-system | 320×568 |  |  |
| Variants - Link Element 2 | artboard | Nuri design-system | 340×135 |  |  |
| Variants - Link Element 1 | artboard | Nuri design-system | 340×96 |  |  |
| Variants - List Element 2 | artboard | Nuri design-system | 288×96 |  |  |
| Variants - List Element 3 | artboard | Nuri design-system | 288×96 |  |  |
| Variants - List Element 4 | artboard | Nuri design-system | 288×72 |  |  |
| Variants - List Element 5 | artboard | Nuri design-system | 288×96 |  |  |
| Variants - List Element 1 | artboard | Nuri design-system | 288×96 |  |  |
| Size and Padding - Bottom Sheet | artboard | Nuri design-system | 802×476 |  |  |
| Anatomy - Bottom Sheet | artboard | Nuri design-system | 802×434 |  |  |
| DONT 4 Example Text | artboard | Nuri design-system | 320×568 |  |  |
| DONT 3 Example Text with icon | artboard | Nuri design-system | 320×568 |  |  |
| DO 3 Example Text with icon | artboard | Nuri design-system | 320×568 |  |  |
| DO 2 Example Link  | artboard | Nuri design-system | 320×568 |  |  |
| DONT 1 Example List | artboard | Nuri design-system | 320×568 |  |  |
| DO 1 Example List | artboard | Nuri design-system | 320×568 |  |  |
