#### ​D1.1 Exception levels

#### D1.1 Exception levels

<div class="documents-inline-definition-list">

R <sub>FYTFG</sub>  
<div id="fytfg">

The architecture defines four *Exception levels*: EL0, EL1, EL2, and EL3.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VPSDB</sub>  
<div id="vpsdb">

EL3 is the highest Exception level and EL0 the lowest. Therefore, EL3 is higher than EL2, EL2 is higher than EL1, and EL1 is higher than EL0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CCQWK</sub>  
<div id="ccqwk">

Unprivileged execution is any execution that occurs at EL0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WRRKQ</sub>  
<div id="wrrkq">

EL2 provides support for the virtualization of EL0 and EL1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NXCRB</sub>  
<div id="nxcrb">

A PE:

- Implements EL1 and EL0.

- Also implements EL3 and EL2 if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented.

In a PE without FEAT_RME, all the following are true:

- Whether EL3 is implemented is <span class="small">IMPLEMENTATION DEFINED</span>.

- Whether EL2 is implemented is <span class="small">IMPLEMENTATION DEFINED</span>.

- Implementing a contiguous set of Exception levels is not required.

For which *Security state* each Exception level can be in, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels/-D1-1-2-Security-states?lang=en#beijbibh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels/-D1-1-2-Security-states?lang=en#beijbibh">Security states</a>.

For which *Execution state* each Exception level is using, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels/-D1-1-1-Execution-state?lang=en#beihghcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels/-D1-1-1-Execution-state?lang=en#beihghcc">Execution states</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZZNS</sub>  
<div id="nzzns">

The current Exception level changes only when any of the following occur:

- Taking an exception.

- Returning from an exception.

- Processor reset.

- Exiting from Debug state.

- If in Debug state, executing a `DCPSx` instruction.

- If in Debug state, executing a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-151-DRPS?lang=en#isa_drps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-151-DRPS?lang=en#isa_drps"><code>DRPS</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XRQKF</sub>  
<div id="xrqkf">

The *target Exception level* is the Exception level to which an exception is taken.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFJBB</sub>  
<div id="ffjbb">

Each exception type has a target Exception level that is either:

- Implicit in the type of the exception.

- Defined by configuration bits in the System registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TKYYF</sub>  
<div id="tkyyf">

An exception cannot be taken to EL0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNTPB</sub>  
<div id="qntpb">

An exception cannot cause entry to a lower Exception level.

</div>

</div>
