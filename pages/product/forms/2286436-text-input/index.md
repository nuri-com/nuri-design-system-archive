# Text input

- page id: `2286436`
- navigation: Product / Forms
- last updated: 2022-05-02T09:45:25.556Z
- version id: 95446781

---
title: Text input
url: 
introduction: A text input is a field that allows users to enter text into.
---

# Overview
## Introduction

Text inputs allow users to enter text with a keyboard. We often use them in forms to collect information to be used by a program.

### Input types

Text input can display user input in two different ways:

* **Text input** with a single line of text
* **Text area** with several lines of text in a fixed height text input 

## Anatomy

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=807:32663">

![](../../../../assets/mcp/35037184037a887a8ad90888375fba2f59689f27eb10bddfd5ca3703ec72211d.png)

**Anatomy - Input**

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

**1.** **Containers** improve the discoverability of text fields by creating a contrast between the text field and surrounding content. The container has rounded top corners and square bottom corners.

**2. Label text** is used to inform users as to what information is requested for a text field. Every text field should have a label. Label text should always be visible, moving from the middle of the text field to the top (if the field is selected).

**3. Input text** is text the user has entered into a text field

**4. Helper text** conveys additional guidance about the input field, such as how it will be used. It should only take up a single line. In some cases, helper text can be swapped with error text that will guide users. Error messages are displayed below the input line, replacing helper text until fixed.

**5.** **Trailing icon** is mostly used for actions like showing a password with an eye icon or giving voice input with a microphone icon, etc. 

**6.** **Activation indicator** set focus to active input field.

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=815:31516">

![](../../../../assets/mcp/5aaf99cf379fb372b98c97b5035c9ff415cf5b34038b2363b4292f7e10dc739b.png)

**Trailing Icon Variants**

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
| Size | W: 416 px; H: 333 px |
| Opacity | 100% |

<notes>

**1. Password visibility toggle**

Password fields can be built to show and hide text with an icon only button.




**2. Dropdown icon**

A dropdown arrow indicates that a text field has a nested selection component.




**3. Valid or error icon**

Iconography can indicate both valid and invalid inputs, making error states clear for colorblind users.

</notes>

</design>

---

### States

**Text input**

Text inputs are single-line fields, as the cursor reaches the right field edge, text longer than the input line automatically scrolls left.

Single-line fields are not suitable for collecting long responses. For those, use a text area instead.

Text input has six states — **enabled, focus, filled, disable (read only), success** and **error.** 

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31438">

![](../../../../assets/mcp/c873e9be51202a5e779070cf9f8aa8f1af52b6aaccb01dd078cbe6461deee8d4.png)

**State - Default**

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
| Size | W: 375 px; H: 127 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31450">

![](../../../../assets/mcp/e90550653fe014f4b5cd72d9b5a57e20f6d9996c67797ede9414cf666ec37188.png)

**State - Focus**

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
| Size | W: 375 px; H: 127 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31471">

![](../../../../assets/mcp/521f87c585ebc988d16700f98b2084bf252ea104da6a310617fae8b9dface37e.png)

**State - Filled**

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
| Size | W: 375 px; H: 127 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31500">

![](../../../../assets/mcp/c7d7ca62cb2af46256e396ee7fdbb6e8986c8c1376331ec18f68af2728c3e02a.png)

**State - Disable**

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
| Size | W: 375 px; H: 127 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31560">

![](../../../../assets/mcp/3fae9e3c6ce221940a7be1801266990350ec7314d3a00909f0ae699db33421bb.png)

**State - Succes**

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
| Size | W: 375 px; H: 102 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=809:31532">

![](../../../../assets/mcp/4121ffdb079daf6e16572c7f48246b7d6ba681f5fb4a4bbd2a71eff358e7f127.png)

**State - Error**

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
| Size | W: 375 px; H: 127 px |
| Opacity | 100% |

</design>

**Text area** 

Text areas are taller than text fields and wrap overflow text onto a new line. They are a fixed height and scroll vertically when the cursor reaches the bottom of the field.

The large initial size indicates that longer responses are possible and encouraged.

Text areas has has six states — **enabled, focus, filled, disable (read only), success** and **error.** 

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31664">

![](../../../../assets/mcp/4ab3947c2516553dd4ad65780d99bc110504319d9fc44b021e766dc95c172d5b.png)

**State - Area - Default**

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
| Size | W: 375 px; H: 184 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31821">

![](../../../../assets/mcp/b9f08ce6a537dbe70d4b451a6e0bfb43f4a5ce659ee8b4d4b291158379cfa37f.png)

**State - Area - Focus**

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
| Size | W: 375 px; H: 184 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31839">

![](../../../../assets/mcp/d0d5ebb5d584dd24bbfc9017c751c66037853332e80ad708e5e691ccbd11a1f3.png)

**State - Area - Filled**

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
| Size | W: 375 px; H: 184 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31853">

![](../../../../assets/mcp/e857ddc65b31e62da7489787cd1567df2ac7d838ddf19bb285bc8fdee3205d6d.png)

**State - Area - Disbale**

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
| Size | W: 375 px; H: 184 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31872">

![](../../../../assets/mcp/189e28db76a64ef4e74db110bf04cb2ee8a91bd2be51e4ff93e8e1c7a0c1a5f2.png)

**State - Area - Success**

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
| Size | W: 375 px; H: 158 px |
| Opacity | 100% |

</design>

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=810:31865">

![](../../../../assets/mcp/54fb00f5e9f5b30c97c1a8fa856f9d90ca45a452cf4defed0a2a008d65bdfda3.png)

**State - Area - Error**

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
| Size | W: 375 px; H: 184 px |
| Opacity | 100% |

</design>

---

### Validation

**Success indicator**

* Indicate Successful Entry for input fields
* Inline validation (a green checkmark) is used to indicate successful completion. It appears as if the field value is being typed and would prevent users from guessing or checking multiple times if what they’ve entered meets the guidelines set by the system.
* Don’t validate after each character is typed.
* The inline validation messages should appear **500 milliseconds** after the user has stopped typing/after the input field is out of focus.

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=817:31797">

![](../../../../assets/mcp/72b70d78e2e1a529a0140535cb4a5099f6cfb97b259713a823bc1b9f760cb121.png)

**Validation - Succes**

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
| Size | W: 375 px; H: 180 px |
| Opacity | 100% |

</design>

**Error indicator**

* Indicate Error Entry for input fields
* Inline validation (a red exclamation mark) is used to indicate an error. It appears as if the field value is being typed and would prevent users from guessing or checking multiple times if what they’ve entered meets the guidelines set by the system.
* Don’t validate after each character is typed.
* The inline validation messages should appear **500 milliseconds** after the user has stopped typing/after the input field is out of focus.

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=817:31832">

![](../../../../assets/mcp/56be09deab81a3e844304d3626114fb4292c2424fc020c9758f6ad78ef9f6f41.png)

**Validation - Error**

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
| Size | W: 375 px; H: 333 px |
| Opacity | 100% |

</design>

* 
---

# Usage
## Size and Padding

<design figma-url="https://www.figma.com/design/b1MzhkuMxqiI89kktPhBwH/?node-id=807:32725">

![](../../../../assets/mcp/f769e836b271f1da4af937dd52714bca11a52c1fb8f3eb0520c48133aad745d1.png)

**Size and Padding - Input**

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
| Size | W: 802 px; H: 365 px |
| Opacity | 100% |

</design>

---

### Character Limit 

The number of characters is a guideline and has to be checked with the final copy text 

<design>

![](../../../../assets/mcp/768ed3961309abe51df634725dca2da7b595225b3330924352b598942a82ab54.png)

**Character limit - Input**

</design>

---

## Guidelines

* Keep input labels brief and use placeholder or supporting text to add additional explanatory information if necessary.
* Use an Input Icon to clarify the value of an input field.
* If you limit the number of characters in a field, you should display a counter to inform the user of the limitation.
* Field widths should roughly approximate the intended input. A field for a three-character month, for example, shouldn’t appear to accommodate twenty characters.
* Use status to provide user feedback for errors and warnings.
---

## Design assets

| Item | Kind | Figma library | Size | Image | Figma JSON |
|---|---|---|---|---|---|
| Validation - Succes | artboard | Nuri design-system | 375×180 |  |  |
| Character limit - Input | artboard | Nuri design-system | 802×250 |  |  |
| Size and Padding - Input | artboard | Nuri design-system | 802×365 |  |  |
| Validation - Error | artboard | Nuri design-system | 375×333 |  |  |
| State - Area - Default | artboard | Nuri design-system | 375×184 |  |  |
| State - Area - Focus | artboard | Nuri design-system | 375×184 |  |  |
| State - Area - Filled | artboard | Nuri design-system | 375×184 |  |  |
| State - Area - Disbale | artboard | Nuri design-system | 375×184 |  |  |
| State - Area - Error | artboard | Nuri design-system | 375×184 |  |  |
| State - Area - Success | artboard | Nuri design-system | 375×158 |  |  |
| Trailing Icon Variants | artboard | Nuri design-system | 416×333 |  |  |
| Anatomy - Input | artboard | Nuri design-system | 802×250 |  |  |
| State - Default | artboard | Nuri design-system | 375×127 |  |  |
| State - Focus | artboard | Nuri design-system | 375×127 |  |  |
| State - Filled | artboard | Nuri design-system | 375×127 |  |  |
| State - Disable | artboard | Nuri design-system | 375×127 |  |  |
| State - Error | artboard | Nuri design-system | 375×127 |  |  |
| State - Succes | artboard | Nuri design-system | 375×102 |  |  |
