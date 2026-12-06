# Text input (raw delta export)

page id `2286436`


## Tab: Overview

## Introduction
Text inputs allow users to enter text with a keyboard. We often use them in forms to collect information to be used by a program.

### Input types
Text input can display user input in two different ways:
- **Text input** with a single line of text
- **Text area** with several lines of text in a fixed height text input

## Anatomy

**Design assets:** Anatomy - Input

**1.** **Containers **improve the discoverability of text fields by creating a contrast between the text field and surrounding content. The container has rounded top corners and square bottom corners.
**2. Label text** is used to inform users as to what information is requested for a text field. Every text field should have a label. Label text should always be visible, moving from the middle of the text field to the top (if the field is selected).
**3. Input text** is text the user has entered into a text field
**4. Helper text **conveys additional guidance about the input field, such as how it will be used. It should only take up a single line. In some cases, helper text can be swapped with error text that will guide users. Error messages are displayed below the input line, replacing helper text until fixed.
**5.** **Trailing icon** is mostly used for actions like showing a password with an eye icon or giving voice input with a microphone icon, etc.
**6.** **Activation indicator** set focus to active input field.

**Design assets:** Trailing Icon Variants

---

### States
**Text input**
Text inputs are single-line fields, as the cursor reaches the right field edge, text longer than the input line automatically scrolls left.
Single-line fields are not suitable for collecting long responses. For those, use a text area instead.
Text input has six states — **enabled, focus, filled, disable (read only), success **and** error. **

**Design assets:** State - Default, State - Focus, State - Filled, State - Disable, State - Error, State - Succes

**Text area **
Text areas are taller than text fields and wrap overflow text onto a new line. They are a fixed height and scroll vertically when the cursor reaches the bottom of the field.
The large initial size indicates that longer responses are possible and encouraged.
Text areas has has six states — **enabled, focus, filled, disable (read only), success **and** error. **

**Design assets:** State - Area - Default, State - Area - Focus, State - Area - Filled, State - Area - Disbale, State - Area - Error, State - Area - Success

---

### Validation
**Success indicator**
- Indicate Successful Entry for input fields
- Inline validation (a green checkmark) is used to indicate successful completion. It appears as if the field value is being typed and would prevent users from guessing or checking multiple times if what they’ve entered meets the guidelines set by the system.
- Don’t validate after each character is typed.
- The inline validation messages should appear **500 milliseconds** after the user has stopped typing/after the input field is out of focus.

**Design assets:** Validation - Succes

**Error indicator**
- Indicate Error Entry for input fields
- Inline validation (a red exclamation mark) is used to indicate an error. It appears as if the field value is being typed and would prevent users from guessing or checking multiple times if what they’ve entered meets the guidelines set by the system.
- Don’t validate after each character is typed.
- The inline validation messages should appear **500 milliseconds** after the user has stopped typing/after the input field is out of focus.

**Design assets:** Validation - Error

-


## Tab: Usage

## Size and Padding

**Design assets:** Size and Padding - Input

---

### Character Limit
The number of characters is a guideline and has to be checked with the final copy text

**Design assets:** Character limit - Input

---

## Guidelines
- Keep input labels brief and use placeholder or supporting text to add additional explanatory information if necessary.
- Use an Input Icon to clarify the value of an input field.
- If you limit the number of characters in a field, you should display a counter to inform the user of the limitation.
- Field widths should roughly approximate the intended input. A field for a three-character month, for example, shouldn’t appear to accommodate twenty characters.
- Use status to provide user feedback for errors and warnings.
