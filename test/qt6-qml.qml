import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
Item {
    width: 720; height: 520
    Rectangle { anchors.fill: parent; color: "#f5f5f5" }
    ColumnLayout {
        anchors.fill: parent; anchors.margins: 16; spacing: 10
        RowLayout {
            spacing: 8
            Button { text: "Push Button" }
            Button { text: "Default"; highlighted: true }
            Button { text: "Disabled"; enabled: false }
            ComboBox { model: ["Combo item", "Second"]; Layout.preferredWidth: 160 }
        }
        RowLayout {
            spacing: 8
            TextField { text: "Line edit"; Layout.fillWidth: true }
            TextField { placeholderText: "Placeholder"; Layout.fillWidth: true }
            CheckBox { text: "Checkbox"; checked: true }
            RadioButton { text: "Radio"; checked: true }
        }
        RowLayout {
            spacing: 12
            Slider { value: 0.4; Layout.fillWidth: true }
            SpinBox { value: 42 }
            ProgressBar { value: 0.65; Layout.fillWidth: true }
        }
        GroupBox {
            title: "Group box"; Layout.fillWidth: true
            GridLayout { columns: 2
                Label { text: "Label" }
                TextField { text: "Value"; Layout.fillWidth: true }
                CheckBox { text: "Option A" }
                CheckBox { text: "Option B" }
            }
        }
        TextArea { text: "Text area\nsecond line"; Layout.fillWidth: true; Layout.fillHeight: true }
    }
}
