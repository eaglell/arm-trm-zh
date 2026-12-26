##### ​I2.2.2 Halt-on-debug

##### I2.2.2 Halt-on-debug

The <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr">CNTCR</a> register provides an enable bit for an <span class="small">OPTIONAL</span> Halt-on-debug signal.

When the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr">CNTCR</a>.HDBG bit is set to 1, and the Halt-on-debug signal is implemented and asserted, the system counter is halted. Otherwise, the system counter ignores the state of this signal.

Where the system counter implements a Halt-on-debug signal and the system supports halting the system counter, Arm recommends that the Halt-on-debug signal can be controlled by a debugger using the Embedded Cross-Trigger (ECT) using a system-level cross-trigger interface that includes:

- A debug request output trigger event that asserts the Halt-on-debug signal.

- A restart request output trigger event that deasserts the Halt-on-debug signal.

For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger?lang=en#h5chddchge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger?lang=en#h5chddchge">About the Embedded Cross-Trigger</a>.

> #### Note
>
> Software must use the Halt-on-debug enable bit to ensure that the timers cannot be halted maliciously in an attempt to prohibit progress.

For more information about Halt-on-debug, contact Arm.
