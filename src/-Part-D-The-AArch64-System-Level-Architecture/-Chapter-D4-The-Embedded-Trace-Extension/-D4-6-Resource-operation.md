#### ​D4.6
Resource operation

#### D4.6 Resource operation

<div class="documents-inline-definition-list">

I <sub>PKCDG</sub>  
<div id="pkcdg">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> has a number of resources that can be used to provide advanced filtering functionality.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PWBZK</sub>  
<div id="pwbzk">

The resources operate in one of the following states:

Running  
All the resources are active.

Pausing  
The resources are progressing to the Paused state.

Paused  
All the resources are static and inactive except for External Input Selectors.

<div id="fig_mdfig_resources_operation" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-16 Resources operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897ca?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897ca" alt="Resources operation" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HWYYK</sub>  
<div id="hwyyk">

As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_system_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_system_behaviors">System behaviors</a>, the trace unit can be disabled by either:

- Setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a>.EN to 0.

- Locking the OS Lock, by setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1">OSLAR_EL1</a>.OSLK to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JLLVN</sub>  
<div id="jllvn">

While the resources are in the Running state, and when any of the following occur, the resources enter the Pausing state:

- The trace unit becomes disabled.

- The trace unit enters the low-power state.

- The PE begins executing in a Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YWDVJ</sub>  
<div id="ywdvj">

While the resources are in the Pausing state, the resources enter the Paused state in finite time.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LYFDT</sub>  
<div id="lyfdt">

While the trace unit is in the Paused state, when all of the following are true, the resources enter the Running state:

- The trace unit is enabled.

- The trace unit is not in the low-power state.

- The PE is not executing in a Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TMPZZ</sub>  
<div id="tmpzz">

A trace unit buffer overflow has no impact on the behavior of the resources.

</div>

</div>
