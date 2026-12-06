# Snackbar

- page id: `1933776`
- navigation: Product / Overlays
- last updated: 2022-05-02T09:49:18.292Z
- version id: 95446511

---
title: Snackbar
url: 
introduction: The snackbar component is used to provide non-disruptive feedback about the outcome of an event.
---

# Usage
## Sizes & Padding

Positioning guide for the Snackbar on 320px mobile screens. (320px is used for production and small screens like the iPhone SE)

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=405:4034">

![](../../../../assets/mcp/d9dc601a6d8f2c9273d4145298f62eb6796a253c37b13a0ad30ebdf87d5bc2e8.png)

**320 Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 942 px; H: 436 px |
| Opacity | 100% |

</design>

---

Positioning guide for the Snackbar on 375px mobile screens. (375px is used for production and larger screens like the iPhone 11 Pro)

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=405:4037">

![](../../../../assets/mcp/08502a0fdf13b77eb0d75a31d1e88b377100985331476d7a0204c94e1041562d.png)

**375 Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Borders | Weight | 1 px |
| Borders | Align | Inside |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 942 px; H: 436 px |
| Opacity | 100% |

</design>

---

### Character limit

The number of characters is a guideline and has to be checked with the final copy text 

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=1105:32055">

![](../../../../assets/mcp/5c428ec017ec3c2afbf45a49633105635f90f9a9c695c427220c125fd1b0cb20.png)

**Character Limit**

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
| Size | W: 660 px; H: 109 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=1105:32065">

![](../../../../assets/mcp/03cf5339b3e388adb00e1eed56ac7d9f0201db107a5ada06c66a31eaf3ffa636.png)

**Character Limit 2**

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
| Size | W: 660 px; H: 109 px |
| Opacity | 100% |

</design>
---

# Overview
## Introduction

Snackbar can be configured to appear at the bottom of an application or a website window.

Snackbar may occasionally contain an action (for example undo, add, retry...) but should not contain icons.

---

* From bottom above tabbar ios={bottom=90px}, android={bottom=60px}
* Show for 2 - 3 secs based on how much content we have
* Description is optional

---

## Anatomy

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=405:2220">

![](../../../../assets/mcp/b475c5ebb354c4bc144a2bd9256f6833b7bb1df02d7d57edec732dc3f92c4ef5.png)

**Snackbar Anatomie**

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
| Size | W: 802 px; H: 250 px |
| Opacity | 100% |

</design>

---

### Content

Snackbar are directly related to the operation performed, following an action taken by the user

### Temporary

The snackbar can disappear automatically after a set time or can be dismissed by the user. 

### Frequency

Only one snackbar may be displayed at a time. If multiple snackbars need to appear, the new replace the previous.

---

## Variants

Viewport 320px (for small mobile screens like iPhone SE)

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=3241:2331">

![](../../../../assets/mcp/02f54ee479ec39bbcc1ba6be4ae2ca72b4a7712b09e4742a0cd48fce5fdd9fc0.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #2C232E |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 288 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=3241:2326">

![](../../../../assets/mcp/f1d4973977ad60182244db447c0ae88991b2e645ad444eaea98ea930a4029511.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #1CC18C |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 288 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=3241:2321">

![](../../../../assets/mcp/acb46bdb2027777117e931ec123d9d5d681f47452a0878e0040bcd8a14e9a845.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #FFB464 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 288 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=3241:2316">

![](../../../../assets/mcp/5c3b39ee3e9f81fc85471d5c9ca3a60bf39d4d14aaacc53e2115a6b0752b2457.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #FF2500 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 288 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

Viewport 375px (for larger mobile screens like iPhone 11 Pro)

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=191:273">

![](../../../../assets/mcp/4c80ce256da05a4436cbb6f3f9b5612728060cf477e7f6dd01d7dcf1133ddd73.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #2C232E |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 327 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=192:41">

![](../../../../assets/mcp/954441d9f89e73a5567f7a5b30f46feea096c8ea02902c166ed3ce3e5ca48e44.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #1CC18C |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 327 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=192:48">

![](../../../../assets/mcp/daabba75aeb947e01a424326b280ba14a8ad3dd9c8e56dcd98c60e8de53cbe43.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #FFB464 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 327 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>

<design figma-url="https://www.figma.com/design/zzXM4WwZ3jSuDZMEgzGXV3/?node-id=192:55">

![](../../../../assets/mcp/2fffda3b8cf4f02f877d2ef99d197af44dcd2ccc5b7d5850c49ec9e796ac0593.png)

**Snackbar**

**Style**

| Group | Name | Value |
|:--- |:--- |:--- |
| Fills | Fill | #FF2500 |
| Borders | Weight | 1 px |
| Borders | Align | Inside |
| Borders | Border radius | 8px |

**Attributes**

| Attribute | Value |
|:--- |:--- |
| Position | X: 0 px; Y: 0 px |
| Size | W: 327 px; H: 64 px |
| Opacity | 100% |
| Border radius | 8px |

</design>
---

## Design assets

| Item | Kind | Figma library | Size | Image | Figma JSON |
|---|---|---|---|---|---|
| snackbar | symbol | Components & Elements | 327×64 |  |  |
| snackbar | symbol | Components & Elements | 327×64 |  |  |
| snackbar | symbol | Components & Elements | 327×64 |  |  |
| snackbar | symbol | Components & Elements | 327×64 |  |  |
| 375 Snackbar | symbol | Nuri design-system | 942×436 |  |  |
| Character Limit | artboard | Nuri design-system | 660×109 |  |  |
| Character Limit 2 | artboard | Nuri design-system | 660×109 |  |  |
| snackbar | symbol | Components & Elements | 319×64 |  |  |
| snackbar | symbol | Components & Elements | 319×64 |  |  |
| snackbar | symbol | Components & Elements | 319×64 |  |  |
| snackbar | symbol | Components & Elements | 319×64 |  |  |
| Snackbar Anatomie | symbol | Nuri design-system | 802×250 |  |  |
| 320 Snackbar | symbol | Nuri design-system | 942×436 |  |  |
