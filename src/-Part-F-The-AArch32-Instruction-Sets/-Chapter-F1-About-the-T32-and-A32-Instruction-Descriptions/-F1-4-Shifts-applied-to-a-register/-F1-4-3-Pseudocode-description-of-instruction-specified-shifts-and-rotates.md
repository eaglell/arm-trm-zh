##### ​F1.4.3 Pseudocode description of
instruction-specified shifts and rotates

##### F1.4.3 Pseudocode description of instruction-specified shifts and rotates

The pseudocode enumeration <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-76-SRType?lang=en#asl_type_srtype" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-76-SRType?lang=en#asl_type_srtype"><code>SRType</code></a> `{}` defines the shift types. Shift and rotate instruction decode is described by the pseudocode function:

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-72-DecodeImmShift?lang=en#asl_func_decodeimmshift_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-72-DecodeImmShift?lang=en#asl_func_decodeimmshift_2"><code>DecodeImmShift</code></a>`()` for a constant shift.

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-73-DecodeRegShift?lang=en#asl_func_decoderegshift_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-73-DecodeRegShift?lang=en#asl_func_decoderegshift_1"><code>DecodeRegShift</code></a>`()` for a register controlled shift.

Shift and rotate operations are made by the pseudocode function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-77-Shift?lang=en#asl_func_shift_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-77-Shift?lang=en#asl_func_shift_5"><code>Shift</code></a>`()`.
