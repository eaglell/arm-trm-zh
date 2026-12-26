##### ​D4.5.4 Trace unit behavior on a trace unit
buffer overflow

##### D4.5.4 Trace unit behavior on a trace unit buffer overflow

<div class="documents-inline-definition-list">

R <sub>PQGXB</sub>  
<div id="pqgxb">

When a trace unit buffer overflow occurs, trace generation becomes inoperative until the trace unit can recover from the overflow.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RQHFH</sub>  
<div id="rqhfh">

When a trace unit buffer overflow occurs, the trace unit does not output a partial trace packet, that is, the trace unit can only output complete packets.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDCNT</sub>  
<div id="tdcnt">

The *Overflow element* indicates to a trace analyzer that a trace unit buffer overflow has occurred. For more details on the generation of an *Overflow element*, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-10-Element-Generation?lang=en#mdsec_overflowelementgeneration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-10-Element-Generation?lang=en#mdsec_overflowelementgeneration">Overflow element</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DQBDH</sub>  
<div id="dqbdh">

When the trace unit recovers from a trace unit buffer overflow, the following occur:

- Trace protocol synchronization is requested.

- Trace protocol synchronization occurs before the trace unit outputs any packets.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VQYYH</sub>  
<div id="vqyyh">

When an Overflow packet is generated, the trace unit might output any of the following packets before it outputs an Alignment Synchronization packet:

- Event packet.

- Overflow packet.

- Discard packet.

- Ignore packet.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YYNRQ</sub>  
<div id="yynrq">

Arm recommends that the Alignment Synchronization packet is the first packet output after the Overflow packet.

</div>

</div>
