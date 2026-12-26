##### ​D4.3.10 Other elements

##### D4.3.10 Other elements

###### D4.3.10.1 Event element

<div class="documents-inline-definition-list">

I <sub>RBKYZ</sub>  
<div id="rbkyz">

The *Event element* indicates when a programmed *ETEEvent* occurs and its payload contains a number to identify the *ETEEvent* number. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-28-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_aarch64_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-28-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_aarch64_trceventctl0r">TRCEVENTCTL0R</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-29-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_aarch64_trceventctl1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-29-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_aarch64_trceventctl1r">TRCEVENTCTL1R</a>, for information about the programming of arbitrary *ETEEvents*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SMLVB</sub>  
<div id="smlvb">

*Event elements* maintain order relative to other *Event elements*.

</div>

</div>

###### D4.3.10.2 Overflow element

<div class="documents-inline-definition-list">

I <sub>RFQKZ</sub>  
<div id="rfqkz">

The *Overflow element* indicates that the trace unit buffer has overflowed, and at least one trace element might have been lost.

</div>

</div>
