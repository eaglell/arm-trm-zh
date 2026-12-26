#### ​H4.6 Interrupt-driven use of the
DCC

#### H4.6 Interrupt-driven use of the DCC

Arm recommends implementations provide a level-sensitive DCC interrupt request through the <span class="small">IMPLEMENTATION DEFINED</span> interrupt controller as a Private Peripheral Interrupt for the originating PE.

> #### Note
>
> - In addition to connection to the interrupt controller Arm also recommends **COMMIRQ**, **COMMTX**, and **COMMRX** signals that might be implemented for use by any legacy system peripherals.
>
> - GICv3 reserves a Private Peripheral Interrupt number for the **COMMIRQ** interrupt.

The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babfibbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babfibbe">DCCINT</a> register provides a first level of interrupt masking within the PE, meaning only a single interrupt source, **COMMIRQ**, is needed at the interrupt controller.

See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register/-H4-5-Synchronization-of-DCC-and-ITR-accesses/-H4-5-3-Synchronization-of-DCC-interrupt-request-signals?lang=en#babbfdgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register/-H4-5-Synchronization-of-DCC-and-ITR-accesses/-H4-5-3-Synchronization-of-DCC-interrupt-request-signals?lang=en#babbfdgb">Synchronization of DCC interrupt request signals</a>.
