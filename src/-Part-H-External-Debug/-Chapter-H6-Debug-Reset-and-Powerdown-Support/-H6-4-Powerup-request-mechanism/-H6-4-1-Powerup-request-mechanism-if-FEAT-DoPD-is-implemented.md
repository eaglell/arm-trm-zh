##### ​H6.4.1 Powerup request mechanism if
FEAT_DoPD is implemented

##### H6.4.1 Powerup request mechanism if FEAT_DoPD is implemented

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, the external debug component implements an <span class="small">OPTIONAL</span> powerup request mechanism.

If the powerup request mechanism is implemented, Arm strongly recommends that the powerup request is a CoreSight Class `0x9` ROM table block that contains both:

- A parent entry for the debug registers of the PE.

- A parent entry for the PMU registers of the PE, if the <span class="small">OPTIONAL</span> PMU with an external debug interface is implemented.

A parent entry of a component is an entry in a ROM table that either locates the component, or locates another ROM table that contains the parent entry for the component.

> #### Note
>
> The ROM table and any descendants might describe other debug components, including debug components for other PEs.
>
> The ROM table might have a parent entry in a second ROM table and that parent entry might also have a powerup request mechanism in the second ROM table. This applies recursively.

The parent entries for the debug components have the following properties:

For the debug registers and Performance Monitors registers:  
These components are in the Core power domain.

The POWERIDVALID bit is 1.

All parent entries must have the same <span class="small">IMPLEMENTATION DEFINED</span> POWERID value.

> #### Note
>
> The <span class="small">IMPLEMENTATION DEFINED</span> POWERID value does not need to be unique for each PE.

For the CTI registers:  
This component is in the Debug power domain.

The POWERIDVALID bit is <span class="small">IMPLEMENTATION DEFINED</span>.

If the POWERIDVALID bit is 1, the entries must have a valid POWERID value.

> #### Note
>
> If the Core power domain can be powered down independently of the Debug power domain, Arm recommends the system implements an external debug component with a powerup request mechanism which can request the Core power domain to be powered up.

For more information about CoreSight Class `0x9` ROM Tables, see *ARM<sup>®</sup> CoreSight™ Architecture Specification*.

On a Cold reset, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babhfcgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babhfcgh">DBGPRCR</a>.CORENPDRQ is set to an <span class="small">IMPLEMENTATION DEFINED</span> choice between 0 and 1 if the powerup request is implemented and asserted, and 0 otherwise.
