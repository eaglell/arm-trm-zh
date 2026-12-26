##### ​D4.5.6 Trace unit power states

##### D4.5.6 Trace unit power states

<div class="documents-inline-definition-list">

I <sub>GNFXM</sub>  
<div id="gnfxm">

The Arm architecture defines the following power states:

Normal  
The trace unit Core power domain is fully powered up and the trace unit registers are accessible.

Standby  
The trace unit Core power domain is on, but there are measures to reduce energy consumption. Standby is transparent, meaning that to software and to an external debugger it is indistinguishable from normal operation.

Retention  
The OS takes some measures, including <span class="small">IMPLEMENTATION DEFINED</span> code sequences and registers, to reduce energy consumption. Trace unit registers cannot be accessed. A trace unit reset does not occur on leaving retention.

Powerdown  
The OS takes some measures to reduce energy consumption by turning the trace unit Core power domain off. Trace registers cannot be accessed. A trace unit reset occurs on leaving powerdown.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MNDVQ</sub>  
<div id="mndvq">

A trace unit might support a low-power state, which is equivalent to the standby state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BMSVN</sub>  
<div id="bmsvn">

A trace unit might support a retention state or a powerdown state, and both of these states are considered to be a state where the trace unit Core power domain is powered down.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZVBZF</sub>  
<div id="zvbzf">

If the trace unit is implemented in a power domain which is separate from the PE power domain, all of the following are true:

- The trace unit Core power domain might be able to be powered down without powering down the PE power domain.

- The trace unit Core power domain is always powered down when the PE power domain is powered down.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CNZJH</sub>  
<div id="cnzjh">

A read of TRCPDSR returns information about the current state of the trace unit.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-6-Trace-unit-power-states?lang=en#tbl_mdtbl_powerstates" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-6-Trace-unit-power-states?lang=en#tbl_mdtbl_powerstates">Table D4-21</a> describes the meanings of the returned value.

<div>

| STICKYPD | POWER | Meaning                                                                                                                                                                                             |
|----------|-------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0b0`    | `0b1` | The trace unit Core power domain is powered and the trace unit registers are accessible.                                                                                                            |
| `0b1`    | `0b1` | The trace unit Core power domain is powered and the trace unit registers are accessible. A trace unit reset or power interruption has occurred so the trace unit register state might not be valid. |

Table D4-21 Meaning of TRCPDSR values

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CMKXK</sub>  
<div id="cmkxk">

When the trace unit Core power domain transitions from powered down to powered up, if the trace unit register state has been preserved over the powerdown, then TRCPDSR.STICKYPD is restored to the value before powerdown.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FQMXQ</sub>  
<div id="fqmxq">

When the trace unit Core power domain transitions from powered down to powered up, if the trace unit register state has not been preserved over the power down then TRCPDSR.STICKYPD is set to `0b1`.

> #### Note
>
> ETE only supports a single power domain and therefore TRCPDSR.POWER is always `0b1`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FRMBB</sub>  
<div id="frmbb">

A system might support a Debug power domain that contains the interface between the trace unit and the external debugger. The Debug power domain usually needs to be powered up when the external debugger needs to connect to the system. Such a Debug power domain is described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains">Resets and power domains</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GYLKD</sub>  
<div id="gylkd">

If the trace unit Core power domain can be powered down independently of the Debug power domain, Arm recommends that the system implements an external debug component with a powerup request mechanism which can request the trace unit Core power domain to be powered up.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZNSNS</sub>  
<div id="znsns">

Arm strongly recommends the powerup request mechanism is a CoreSight Class `0x9` ROM Table containing a parent entry for the trace unit. A parent entry of a component is one of:

- An entry in the ROM table that locates the component.

- An entry in a first ROM table that locates a second ROM table that includes a parent entry for the component.

The second ROM table is a descendant of the first ROM table.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TLYXG</sub>  
<div id="tlyxg">

This definition of a parent entry is recursive, and therefore the powerup request mechanism might be high up in a hierarchy of ROM tables. The ROM table and any descendants might describe other debug components, including debug components for other PEs. The ROM table might have parent entries in other ROM tables, and those parent entries might also have a powerup request mechanism in those ROM tables.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZPCZC</sub>  
<div id="zpczc">

If the powerup request mechanism is implemented, in the Class `0x9` ROM Table containing the powerup request mechanism for the trace unit:

- The POWERIDVALID bit in the parent entry must be `0b1`.

- The POWERID field in the parent entry has an <span class="small">IMPLEMENTATION DEFINED</span> value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DXHPS</sub>  
<div id="dxhps">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the trace unit Core power domain is the PE Core power domain or some other power domain. For more information on the CoreSight Class `0x9` ROM Table, see the Arm<sup>®</sup> CoreSight™ Architecture Specification (ARM IHI 0029).

</div>

</div>
