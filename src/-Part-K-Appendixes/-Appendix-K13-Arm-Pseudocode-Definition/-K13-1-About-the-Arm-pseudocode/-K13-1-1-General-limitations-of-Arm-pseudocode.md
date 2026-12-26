##### ​K13.1.1 General limitations of Arm
pseudocode

##### K13.1.1 General limitations of Arm pseudocode

The pseudocode statements `IMPLEMENTATION_DEFINED`, `SEE`, `UNDEFINED`, and `UNPREDICTABLE` indicate behavior that differs from that indicated by the pseudocode being executed. If one of them is encountered:

- Earlier behavior indicated by the pseudocode is only specified as occurring to the extent required to determine that the statement is executed.

- No subsequent behavior indicated by the pseudocode occurs.

The function bodies annotated with `impdef` are placeholders that allow tools to parse and type-check the ASL. They do not define architectural behavior or impose additional architectural requirements.
