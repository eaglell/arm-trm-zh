##### ​D1.7.4 Using WFI to indicate an idle state
on bus interfaces

##### D1.7.4 Using WFI to indicate an idle state on bus interfaces

<div class="documents-inline-definition-list">

R <sub>TZPSV</sub>  
<div id="tzpsv">

When all of the following are true, the <span class="small">IMPLEMENTATION DEFINED</span> mechanism for entering powerdown state can be completed:

- The <span class="small">IMPLEMENTATION DEFINED</span> mechanism forces quiescence on a PE.

- The <span class="small">IMPLEMENTATION DEFINED</span> mechanism prevents any possible WFI wakeup events.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VWDWJ</sub>  
<div id="vwdwj">

The mechanism for entering powerdown state is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FFGGG</sub>  
<div id="ffggg">

Although the mechanism for entering powerdown state is <span class="small">IMPLEMENTATION DEFINED</span>, the WFI and WFE mechanisms are often used to enter powerdown state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RMBKR</sub>  
<div id="rmbkr">

If a WFI powerdown mechanism is implemented, when a WFI or WFIT instruction is executed, the PE completes all current operations and any associated bus activity also completes. When all current PE operations and associated bus activity are complete, the PE can signal to an external power controller that there is no ongoing bus activity.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CLTZY</sub>  
<div id="cltzy">

After a WFI instruction is executed and all currently executing instructions and related bus activity has completed, the PE is waiting for an interrupt and is in *idle state*. If in idle state, the PE can process memory-mapped or external debug interface accesses to debug registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CYBLG</sub>  
<div id="cyblg">

The indication of idle state to the system normally only applies to the non-debug functional interfaces used by the PE, not the debug interfaces.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DHHKY</sub>  
<div id="dhhky">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-23-OSDLR-EL1--OS-Double-Lock-Register?lang=en#reg_aarch64_osdlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-23-OSDLR-EL1--OS-Double-Lock-Register?lang=en#reg_aarch64_osdlr_el1">OSDLR_EL1</a>.DLK is 1, the PE does not signal the idle state to the control logic unless it can also guarantee that the debug interface is idle. For more information about the OS Double Lock, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-6-Debug-OS-Save-and-Restore-sequences/-H6-6-9-Debug-behavior-when-the-OS-Double-Lock-is-locked?lang=en#cihfdjej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-6-Debug-OS-Save-and-Restore-sequences/-H6-6-9-Debug-behavior-when-the-OS-Double-Lock-is-locked?lang=en#cihfdjej">Debug behavior when the OS Double Lock is locked</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WRZGC</sub>  
<div id="wrzgc">

In a PE that implements separate Core and Debug power domains, the debug interface referred to in this section is the interface between the Core and Debug power domains, since the signal to the power controller indicates that the Core power domain is idle. For more information about the power domains, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg">Power domains and debug</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RFLDH</sub>  
<div id="rfldh">

The exact nature of the debug interface is <span class="small">IMPLEMENTATION DEFINED</span>, but the use of Wait for Interrupt as the only architecturally-defined mechanism that completely suspends execution makes it suitable as the preferred powerdown entry mechanism.

</div>

</div>
