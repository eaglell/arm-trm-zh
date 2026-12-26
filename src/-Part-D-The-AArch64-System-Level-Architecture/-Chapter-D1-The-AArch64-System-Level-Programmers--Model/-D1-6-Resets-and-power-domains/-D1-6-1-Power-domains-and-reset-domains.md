##### ​D1.6.1 Power domains and reset
domains

##### D1.6.1 Power domains and reset domains

<div class="documents-inline-definition-list">

R <sub>JMTZY</sub>  
<div id="jmtzy">

The architecture defines the following power domains:

- The Core power domain.

- The Debug power domain.

- The system counter power domain.

- If trace is implemented, a power domain for the Trace Unit.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras">FEAT_RAS</a> is implemented, there may be one or more <span class="small">IMPLEMENTATION DEFINED</span> error recovery power domains. The relationship between these power domains and other power domains is <span class="small">IMPLEMENTATION DEFINED</span>. For error records associated with the PE, this is the same as the Core power domain.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1">FEAT_AMUv1</a> is implemented, the AMU power domain.

- For *MPAM Memory System Components* (MSC), a power domain for each MSC.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QBPTS</sub>  
<div id="qbpts">

The power domains are described as logical because the architecture does not require two physical power domains.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PDMKB</sub>  
<div id="pdmkb">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether each power domain powers up and powers down separately or together.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZDVQQ</sub>  
<div id="zdvqq">

The Core power domain contains:

- Non-debug registers and logic.

- Self-hosted debug registers and logic.

- Shared debug registers and logic.

- Some external debug registers and logic.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GTVLN</sub>  
<div id="gtvln">

The Debug power domain contains:

- The interface between the PE and the external debugger.

- Some external debug registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MLXWM</sub>  
<div id="mlxwm">

If an external debugger is connected to the PE, the Debug power domain is powered up.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KTSWK</sub>  
<div id="ktswk">

For more information on access permissions for the external debug interface registers, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-6-External-debug-interface-registers/-H8-6-1-Access-permissions-for-the-External-debug-interface-registers?lang=en#h8cihiijjj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-6-External-debug-interface-registers/-H8-6-1-Access-permissions-for-the-External-debug-interface-registers?lang=en#h8cihiijjj">Access permissions for the External debug interface registers</a> or the individual register descriptions.

</div>

</div>
