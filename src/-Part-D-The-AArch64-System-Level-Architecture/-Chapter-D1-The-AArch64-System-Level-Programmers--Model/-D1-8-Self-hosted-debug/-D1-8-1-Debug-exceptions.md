##### ​D1.8.1 Debug exceptions

##### D1.8.1 Debug exceptions

<div class="documents-inline-definition-list">

I <sub>PWPHY</sub>  
<div id="pwphy">

If a debugger has programmed the PE to generate Debug exceptions, the Debug exceptions occur during normal program flow.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DSWBH</sub>  
<div id="dswbh">

For example, a software developer might use a debugger contained in an operating system to debug an application. To do this, the debugger might enable one or more debug exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BXVCF</sub>  
<div id="bxvcf">

The debug exceptions are all of the following:

- Breakpoint Instruction exceptions.

- Breakpoint exceptions.

- Watchpoint exceptions.

- Vector Catch exceptions.

- Software Step exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VYKHK</sub>  
<div id="vykhk">

The PE can only generate a particular debug exception if all of the following are true:

- Debug exceptions are enabled from the current Exception level and Security state. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-3-The-debug-exception-enable-controls/-D2-3-1-Enabling-debug-exceptions-from-the-current-Exception-level-and-Security-state?lang=en#d2beiecibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-3-The-debug-exception-enable-controls/-D2-3-1-Enabling-debug-exceptions-from-the-current-Exception-level-and-Security-state?lang=en#d2beiecibb">Enabling debug exceptions from the current Exception level and Security state</a>. Breakpoint Instruction exceptions are always enabled from the current Exception level and Security state.

- A debugger has enabled that particular debug exception. All of the debug exceptions except for Breakpoint Instruction exceptions have an enable control contained in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1">MDSCR_EL1</a>. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-3-The-debug-exception-enable-controls?lang=en#babdceee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-3-The-debug-exception-enable-controls?lang=en#babdceee">The debug exception enable controls</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GRWSG</sub>  
<div id="grwsg">

Breakpoints and watchpoints can cause entry to Debug state instead of causing debug exceptions. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug?lang=en#chdhghgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug?lang=en#chdhghgi">About External Debug</a>.

</div>

</div>
