# Java Swing Cheat Sheet

## What is Swing?

Swing is Java's GUI (Graphical User Interface) toolkit.

Used to create:

* Windows
* Buttons
* Text Fields
* Menus
* Dialog Boxes
* Tables

Package:

```java
import javax.swing.*;
```

---

# Basic Structure

Most Swing applications start with a `JFrame`.

```text
JFrame (Window)
 ├── JPanel
 │    ├── JButton
 │    ├── JLabel
 │    └── JTextField
```

---

# JFrame

Main application window.

```java
JFrame frame = new JFrame("My App");

frame.setSize(400, 300);

frame.setDefaultCloseOperation(
    JFrame.EXIT_ON_CLOSE
);

frame.setVisible(true);
```

---

# Common JFrame Methods

| Method                        | Purpose        |
| ----------------------------- | -------------- |
| `setSize(w,h)`                | Window size    |
| `setTitle()`                  | Title          |
| `setVisible(true)`            | Show window    |
| `setLocationRelativeTo(null)` | Center screen  |
| `add(component)`              | Add component  |
| `setLayout()`                 | Layout manager |
| `dispose()`                   | Close window   |

---

# JLabel

Display text.

```java
JLabel label =
    new JLabel("Hello Swing");
```

---

# JButton

Clickable button.

```java
JButton button =
    new JButton("Click Me");
```

---

# JTextField

Single-line input.

```java
JTextField field =
    new JTextField(20);
```

20 = preferred column width.

---

# JTextArea

Multi-line input.

```java
JTextArea area =
    new JTextArea(5, 20);
```

Parameters:

```text
rows, columns
```

---

# JCheckBox

Checkbox.

```java
JCheckBox check =
    new JCheckBox("Java");
```

Check state:

```java
check.isSelected();
```

---

# JRadioButton

Single selection.

```java
JRadioButton r1 =
    new JRadioButton("Male");

JRadioButton r2 =
    new JRadioButton("Female");
```

Group them:

```java
ButtonGroup group =
    new ButtonGroup();

group.add(r1);
group.add(r2);
```

---

# JComboBox

Dropdown.

```java
String[] items =
    {"Java", "Python", "C++"};

JComboBox<String> combo =
    new JComboBox<>(items);
```

Get selected:

```java
combo.getSelectedItem();
```

---

# JList

List component.

```java
String[] data =
    {"A", "B", "C"};

JList<String> list =
    new JList<>(data);
```

---

# JOptionPane

Dialogs.

## Message Dialog

```java
JOptionPane.showMessageDialog(
    null,
    "Saved Successfully"
);
```

---

## Input Dialog

```java
String name =
    JOptionPane.showInputDialog(
        "Enter Name"
    );
```

---

## Confirm Dialog

```java
int result =
    JOptionPane.showConfirmDialog(
        null,
        "Are you sure?"
    );
```

Returns:

```text
YES_OPTION
NO_OPTION
CANCEL_OPTION
```

---

# Event Handling

Swing uses listeners.

---

## Button Click

```java
button.addActionListener(
    e -> {
        System.out.println(
            "Clicked"
        );
    }
);
```

---

## Traditional Style

```java
button.addActionListener(
    new ActionListener() {

        @Override
        public void actionPerformed(
                ActionEvent e) {

            System.out.println(
                "Clicked"
            );
        }
    }
);
```

---

# JPanel

Container for components.

```java
JPanel panel =
    new JPanel();

panel.add(button);

panel.add(label);
```

Add panel to frame:

```java
frame.add(panel);
```

---

# Layout Managers

Control component placement.

---

## FlowLayout

Left to right.

```java
frame.setLayout(
    new FlowLayout()
);
```

```text
[A] [B] [C]
```

---

## BorderLayout

```java
frame.setLayout(
    new BorderLayout()
);
```

Regions:

```text
NORTH
SOUTH
EAST
WEST
CENTER
```

Example:

```java
frame.add(button,
          BorderLayout.NORTH);
```

---

## GridLayout

Grid arrangement.

```java
frame.setLayout(
    new GridLayout(
        2, 3
    )
);
```

```text
[A] [B] [C]
[D] [E] [F]
```

---

# JScrollPane

Add scrolling.

```java
JScrollPane scroll =
    new JScrollPane(area);
```

---

# JTable

Display tabular data.

```java
String[][] data = {
    {"1", "Alice"},
    {"2", "Bob"}
};

String[] cols = {
    "ID",
    "Name"
};

JTable table =
    new JTable(data, cols);
```

---

# JMenuBar

Menu system.

```java
JMenuBar menuBar =
    new JMenuBar();

JMenu file =
    new JMenu("File");

JMenuItem open =
    new JMenuItem("Open");

file.add(open);

menuBar.add(file);

frame.setJMenuBar(menuBar);
```

---

# Colors

```java
import java.awt.Color;
```

Examples:

```java
button.setBackground(
    Color.RED
);

button.setForeground(
    Color.WHITE
);
```

---

# Fonts

```java
import java.awt.Font;
```

```java
label.setFont(
    new Font(
        "Arial",
        Font.BOLD,
        20
    )
);
```

---

# Images

```java
ImageIcon icon =
    new ImageIcon("logo.png");

JLabel label =
    new JLabel(icon);
```

---

# Swing Thread Rule

Always create GUI on Event Dispatch Thread.

```java
SwingUtilities.invokeLater(
    () -> {

        JFrame frame =
            new JFrame();

        frame.setVisible(true);

    }
);
```

Interviewers love this question.

---

# Common Interview Questions

## Difference: AWT vs Swing

| AWT                | Swing                |
| ------------------ | -------------------- |
| Heavyweight        | Lightweight          |
| Platform Dependent | Platform Independent |
| Fewer Components   | Rich Components      |

---

## Why Swing Components Start With J?

Examples:

```java
JFrame
JButton
JLabel
JTextField
```

"J" distinguishes Swing from AWT components.

---

## Top Components

```java
JFrame
JPanel
JButton
JLabel
JTextField
JTextArea
JCheckBox
JRadioButton
JComboBox
JTable
JScrollPane
JOptionPane
```

---

# Mini Window Example

```java
JFrame frame =
    new JFrame("Demo");

JButton button =
    new JButton("Click");

frame.add(button);

frame.setSize(300, 200);

frame.setDefaultCloseOperation(
    JFrame.EXIT_ON_CLOSE
);

frame.setVisible(true);
```

---

# Quick Interview Facts

### Main Window

```java
JFrame
```

### Container

```java
JPanel
```

### Button

```java
JButton
```

### Label

```java
JLabel
```

### Text Input

```java
JTextField
```

### Dialog

```java
JOptionPane
```

### Table

```java
JTable
```

### Dropdown

```java
JComboBox
```

### Event Handling

```java
ActionListener
```

### GUI Thread

```java
SwingUtilities.invokeLater(...)
```

---

# Swing in 2026

Swing is still common in:

* University projects
* Legacy enterprise applications
* Interview questions
* Desktop tooling

For new desktop apps, developers often prefer:

* JavaFX
* Electron
* Tauri
* Web-based UIs

But Swing remains important for Java coursework and maintenance of existing applications.
