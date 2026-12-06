# Bottom Sheet (raw delta export)

page id `2239105`


## Tab: Overview

## Introduction
Bottom sheets present a set of choices while blocking interaction with the rest of the screen. They are an alternative to inline menus and simple dialogues on mobile, providing additional room for content, iconography, and actions.
## Anatomy

**Design assets:** Anatomy - Bottom Sheet

---

### Bottom sheet element
Bottom sheets can be built out of the following elements:
- **Titel**
- **List** **element**
  - Icon left
  - Text (mandatory)
  - Subline
  - Link icon
- **1-2 Button**

---

### Example list elements

**Design assets:** Variants - Link Element 2, Variants - Link Element 1, Variants - List Element 2, Variants - List Element 3, Variants - List Element 4, Variants - List Element 5, Variants - List Element 1


## Tab: Usage

## Size and Padding
### Scaling
On mobile devices, bottom sheets extend across the width of a screen and are elevated above the primary content.

**Design assets:** Size and Padding - Bottom Sheet

### Behaviour
**Elevation and scrim**
Modal bottom sheets have a default elevation of 16dp. This elevation allows them to appear over most UI elements and allows them to be pulled up in front of the entire UI to display more options.
A modal bottom sheet causes all content and UI elements behind it to display a scrim, which indicates that they will not respond to user interaction. Tapping the scrim dismisses both the modal bottom sheet and scrim from view.

### **Visibility**
To provide initial access to its top actions, the initial vertical position of modal bottom sheets is capped at 50% of the screen height.
Modal bottom sheets whose contents exceed 50% of the screen height can then be pulled across the full screen, scrolling internally to access their remaining items.
| Sheet height |
| Visibility and behaviour |
| Under 50% of screen height |
| Visible at full height |
| 50 to 100% of screen height |
| Partially visibility at 50% of the screen height. |
| On scroll or surface tap, reveal full sheet. |
| Greater than or equal to 100% of screen height |
| Partially visible at 50% of the screen height. |
| On scroll or container tap, move to the top of screen and scroll contents internally. Add internal action to close. |
### **Control**
Modal bottom sheets appear when triggered by a user action, such as tapping a button or an overflow icon. They can be dismissed by:
- Tapping a menu item or action within the bottom sheet
- Tapping the scrim
- Swiping the sheet down
- Using a close affordance within the bottom sheet’s top app bar, if available

---

### Rules
> **Do** —
