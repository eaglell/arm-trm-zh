##### ​H3.2.8 Syndrome information on Halting
Step

##### H3.2.8 Syndrome information on Halting Step

On entering Debug state on a Halting Step debug event, the PE optionally records information about the debug event:

Halting Step, normal  
An instruction other than a Load-Exclusive instruction was stepped.

Halting Step, exclusive  
A Load-Exclusive instruction was stepped.

Halting Step, no syndrome  
The syndrome data is not available.

If no syndrome is recorded, then <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS is set to Halting Step, no syndrome.

If no instruction was stepped because Halting step entered the active-pending state from the inactive state without passing through the active-not-pending state, then no syndrome is recorded.

This happens when:

- The PE enters directly into the active-pending state on an exception return to a state where halting is allowed from EL3 when halting is prohibited at EL3.

- The active-pending state is entered for other reasons. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea">Synchronization and the Halting Step state machine</a>

When a syndrome is recorded, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS is set to one of:

- Halting step, normal, if the stepped instruction was not a Load-Exclusive instruction.
- Halting step, exclusive, if the stepped instruction was a Load-Exclusive instruction.

> #### Note
>
> A Load-Exclusive instruction is any one of the following:
>
> - In the A64 instruction set, any instruction that has a mnemonic starting with either `LDX` or `LDAX`.
>
> - In the T32 and A32 instruction sets, any instruction that has a mnemonic starting with either `LDREX` or `LDAEX`.

> #### Note
>
> Arm deprecates the use of the Halting Step, normal and Halting Step, exclusive syndrome values, and recommends software treats these values as Halting Step, no syndrome.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-8-Syndrome-information-on-Halting-Step?lang=en#tbl_edscr_status_halting_step_values" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-8-Syndrome-information-on-Halting-Step?lang=en#tbl_edscr_status_halting_step_values">Table H3-5</a> summarizes the possible values that the PE can record in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS.

<div>

| Description                                                                                                     | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS |
|-----------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Syndrome data is not available.                                                                                 | Halting Step, no syndrome.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Syndrome data is available. The instruction stepped was an instruction other than a Load-Exclusive instruction. | Syndrome data is available. Halting Step, normal.                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Syndrome data is available. The instruction stepped was a Load-Exclusive instruction.                           | Syndrome data is available. Halting Step, exclusive.                                                                                                                                                                                                                                                                                                                                                                                                                                               |

Table H3-5 Values that the PE can record in EDSCR.STATUS

</div>
